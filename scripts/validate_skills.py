#!/usr/bin/env python3
"""Deterministic static validator for the acmol/supai-skills repository.

Checks aligned with acmol/supai platform loaders:
  1. SKILL.md YAML frontmatter, required/optional fields, links, and JSON files
     (mirrors supai/core/user_skills.py).
  2. inject/*.md templates: non-empty, UTF-8, no NUL, size limits (2KB/file,
     5KB/total), referenced in SKILL.md, and strict {{var}} placeholder syntax
     (mirrors supai/core/say.py & supai/core/report_theme.py).
  3. .github/workflows/*.yml(yaml): least-privilege read-only permissions,
     concurrency, per-job timeout-minutes, PR/push triggers, and run-script
     injection guard.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path
import re
import sys
from typing import Any

import yaml

# Synced with supai/core/user_skills.py
SKILL_NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}$")
MAX_DESCRIPTION_CHARS = 1024
MAX_VERSION_CHARS = 64
MAX_CATEGORY_CHARS = 32
MAX_AUTHOR_CHARS = 64
MAX_TAG_CHARS = 24
MAX_TAGS_COUNT = 8

# Synced with supai/core/say.py & supai/core/report_theme.py::template_vars()
INJECT_FILENAME_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*\.md$")
PLACEHOLDER_IDENT_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
KNOWN_INJECT_VARS = frozenset({"report_formats", "report_blocks", "report_containers"})
MAX_INJECT_FILE_BYTES = 2048
MAX_INJECT_TOTAL_BYTES = 5120

# GitHub Actions guardrails
ALLOWED_PERMISSION_VALUES = frozenset({"read", "none"})
MAX_WORKFLOW_TIMEOUT_MINUTES = 30
REQUIRED_WORKFLOW_TRIGGERS = frozenset({"pull_request", "push"})
UNTRUSTED_GH_EXPR_RE = re.compile(
    r"\$\{\{\s*github\.event\.(?:issue|pull_request|comment|review|discussion|head_commit|commits|pages)\b[^}]*\}\}"
)

MD_LINK_RE = re.compile(r"(?<!\!)\[[^\]]+\]\(([^)\s]+)\)")


@dataclass(frozen=True)
class ValidationError:
    rule: str
    path: str
    message: str

    def format(self) -> str:
        return f"[{self.rule}] {self.path}: {self.message}"


def _rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def _read_utf8_no_nul(
    path: Path,
    root: Path,
    *,
    nul_rule: str,
    utf8_rule: str,
    errors: list[ValidationError],
) -> str | None:
    raw = path.read_bytes()
    if b"\x00" in raw:
        errors.append(ValidationError(nul_rule, _rel(path, root), "file contains NUL byte"))
        return None
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        errors.append(ValidationError(utf8_rule, _rel(path, root), f"invalid UTF-8: {exc}"))
        return None


def _split_frontmatter(text: str) -> tuple[str | None, str]:
    clean = text.lstrip("\ufeff")
    lines = clean.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, clean
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            fm_text = "\n".join(lines[1:idx])
            body = "\n".join(lines[idx + 1 :])
            return fm_text, body
    return None, clean


def _discover_skill_dirs(root: Path) -> list[Path]:
    dirs: list[Path] = []
    if not root.is_dir():
        return dirs
    for entry in sorted(root.iterdir(), key=lambda p: p.name):
        if entry.name.startswith("."):
            continue
        if entry.is_dir() and (entry / "SKILL.md").exists():
            dirs.append(entry)
    return dirs


def _check_optional_store_text(
    fm: dict[str, Any],
    key: str,
    max_len: int,
    rel_path: str,
    errors: list[ValidationError],
) -> None:
    if key not in fm or fm[key] is None:
        return
    val = fm[key]
    if not isinstance(val, str):
        errors.append(
            ValidationError(f"skill.frontmatter.{key}_invalid", rel_path, f"'{key}' must be a string")
        )
        return
    normalized = " ".join(val.split())
    if len(normalized) > max_len or any(ch in normalized for ch in "<>") or not normalized.isprintable():
        errors.append(
            ValidationError(
                f"skill.frontmatter.{key}_invalid",
                rel_path,
                f"'{key}' must be printable plain text without '<>' and <= {max_len} chars",
            )
        )


def _check_optional_tags(fm: dict[str, Any], rel_path: str, errors: list[ValidationError]) -> None:
    if "tags" not in fm or fm["tags"] is None:
        return
    raw = fm["tags"]
    if isinstance(raw, list):
        items = raw
    elif isinstance(raw, str):
        items = [part.strip() for part in raw.strip().strip("[]").split(",") if part.strip()]
    else:
        errors.append(
            ValidationError("skill.frontmatter.tags_invalid", rel_path, "'tags' must be a list or comma-separated string")
        )
        return
    seen: set[str] = set()
    for item in items:
        if not isinstance(item, str):
            errors.append(
                ValidationError("skill.frontmatter.tags_invalid", rel_path, "every tag must be a string")
            )
            return
        tag = " ".join(item.split())
        if not tag or len(tag) > MAX_TAG_CHARS or any(ch in tag for ch in "<>") or not tag.isprintable():
            errors.append(
                ValidationError(
                    "skill.frontmatter.tags_invalid",
                    rel_path,
                    f"invalid tag {item!r} (max {MAX_TAG_CHARS} printable chars, no '<>')",
                )
            )
            return
        seen.add(tag.lower())
    if len(seen) > MAX_TAGS_COUNT:
        errors.append(
            ValidationError(
                "skill.frontmatter.tags_invalid",
                rel_path,
                f"too many unique tags ({len(seen)} > {MAX_TAGS_COUNT})",
            )
        )


def validate_skills(root: Path) -> list[ValidationError]:
    errors: list[ValidationError] = []
    skill_dirs = _discover_skill_dirs(root)
    if not skill_dirs:
        errors.append(ValidationError("skill.missing", ".", "no skill directories containing SKILL.md found"))
        return errors

    for skill_dir in skill_dirs:
        dir_rel = _rel(skill_dir, root)
        if not SKILL_NAME_RE.fullmatch(skill_dir.name):
            errors.append(
                ValidationError(
                    "skill.dir.invalid_name",
                    dir_rel,
                    f"skill directory name {skill_dir.name!r} does not match {SKILL_NAME_RE.pattern}",
                )
            )

        # Symlink check across the entire skill directory without following links
        for current, dirnames, filenames in os.walk(skill_dir, followlinks=False):
            cur_path = Path(current)
            for name in list(dirnames) + list(filenames):
                candidate = cur_path / name
                if candidate.is_symlink():
                    errors.append(
                        ValidationError(
                            "skill.security.symlink",
                            _rel(candidate, root),
                            "symlinks are forbidden inside skill directories",
                        )
                    )
                    if name in dirnames:
                        dirnames.remove(name)

        skill_md = skill_dir / "SKILL.md"
        skill_md_rel = _rel(skill_md, root)
        if skill_md.is_symlink():
            continue
        text = _read_utf8_no_nul(
            skill_md,
            root,
            nul_rule="skill.encoding.nul_byte",
            utf8_rule="skill.encoding.invalid_utf8",
            errors=errors,
        )
        if text is None:
            continue

        fm_text, body = _split_frontmatter(text)
        if fm_text is None:
            errors.append(
                ValidationError(
                    "skill.frontmatter.missing",
                    skill_md_rel,
                    "SKILL.md must start with a closed YAML frontmatter block ('---' ... '---')",
                )
            )
        else:
            try:
                fm = yaml.safe_load(fm_text)
            except yaml.YAMLError as exc:
                errors.append(
                    ValidationError(
                        "skill.frontmatter.invalid_yaml",
                        skill_md_rel,
                        f"failed to parse YAML frontmatter: {exc}",
                    )
                )
                fm = None
            else:
                if not isinstance(fm, dict):
                    errors.append(
                        ValidationError(
                            "skill.frontmatter.invalid_type",
                            skill_md_rel,
                            "YAML frontmatter must be a key-value mapping",
                        )
                    )
                    fm = None

            if isinstance(fm, dict):
                name = fm.get("name")
                if not isinstance(name, str) or not name.strip():
                    errors.append(
                        ValidationError(
                            "skill.frontmatter.name_required",
                            skill_md_rel,
                            "frontmatter must contain a non-empty string 'name'",
                        )
                    )
                else:
                    if not SKILL_NAME_RE.fullmatch(name):
                        errors.append(
                            ValidationError(
                                "skill.frontmatter.name_invalid",
                                skill_md_rel,
                                f"frontmatter name {name!r} does not match {SKILL_NAME_RE.pattern}",
                            )
                        )
                    if name != skill_dir.name:
                        errors.append(
                            ValidationError(
                                "skill.frontmatter.name_mismatch",
                                skill_md_rel,
                                f"frontmatter name {name!r} does not match directory {skill_dir.name!r}",
                            )
                        )

                desc = fm.get("description")
                if not isinstance(desc, str) or not desc.strip():
                    errors.append(
                        ValidationError(
                            "skill.frontmatter.description_required",
                            skill_md_rel,
                            "frontmatter must contain a non-empty string 'description'",
                        )
                    )
                elif len(desc.strip()) > MAX_DESCRIPTION_CHARS:
                    errors.append(
                        ValidationError(
                            "skill.frontmatter.description_too_long",
                            skill_md_rel,
                            f"description length {len(desc.strip())} exceeds {MAX_DESCRIPTION_CHARS} chars",
                        )
                    )

                if "version" in fm and fm["version"] is not None:
                    ver = fm["version"]
                    if not isinstance(ver, str) or not ver.strip() or len(ver.strip()) > MAX_VERSION_CHARS:
                        errors.append(
                            ValidationError(
                                "skill.frontmatter.version_invalid",
                                skill_md_rel,
                                f"'version' must be a non-empty string <= {MAX_VERSION_CHARS} chars",
                            )
                        )
                _check_optional_store_text(fm, "category", MAX_CATEGORY_CHARS, skill_md_rel, errors)
                _check_optional_store_text(fm, "author", MAX_AUTHOR_CHARS, skill_md_rel, errors)
                _check_optional_tags(fm, skill_md_rel, errors)

            if not body.strip():
                errors.append(
                    ValidationError(
                        "skill.body.empty",
                        skill_md_rel,
                        "SKILL.md body after frontmatter must be non-empty",
                    )
                )

        # Validate markdown local relative links in SKILL.md
        skill_dir_resolved = skill_dir.resolve()
        for match in MD_LINK_RE.finditer(text):
            raw_target = match.group(1).strip()
            if raw_target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_no_anchor = raw_target.split("#", 1)[0]
            if not target_no_anchor:
                continue
            if target_no_anchor.startswith("/") or "\\" in target_no_anchor:
                errors.append(
                    ValidationError(
                        "skill.link.path_traversal",
                        skill_md_rel,
                        f"unsafe link target {raw_target!r}",
                    )
                )
                continue
            resolved_target = (skill_dir / target_no_anchor).resolve()
            try:
                resolved_target.relative_to(skill_dir_resolved)
            except ValueError:
                errors.append(
                    ValidationError(
                        "skill.link.path_traversal",
                        skill_md_rel,
                        f"link target escapes skill directory: {raw_target!r}",
                    )
                )
                continue
            if not resolved_target.exists():
                errors.append(
                    ValidationError(
                        "skill.link.missing_target",
                        skill_md_rel,
                        f"broken relative link target: {raw_target!r}",
                    )
                )

        # Ensure all references/* files are referenced in SKILL.md (otherwise platform sync skips them)
        refs_dir = skill_dir / "references"
        if refs_dir.is_dir() and not refs_dir.is_symlink():
            for ref_file in sorted(refs_dir.rglob("*")):
                if ref_file.is_symlink() or not ref_file.is_file():
                    continue
                rel_in_skill = ref_file.relative_to(skill_dir).as_posix()
                if rel_in_skill not in text:
                    errors.append(
                        ValidationError(
                            "skill.file.unreferenced",
                            _rel(ref_file, root),
                            f"{rel_in_skill!r} is not referenced in {skill_md_rel} and will be skipped by sync",
                        )
                    )

        # Validate all JSON files inside the skill directory
        for json_file in sorted(skill_dir.rglob("*.json")):
            if json_file.is_symlink() or not json_file.is_file():
                continue
            jtext = _read_utf8_no_nul(
                json_file,
                root,
                nul_rule="skill.json.invalid",
                utf8_rule="skill.json.invalid",
                errors=errors,
            )
            if jtext is None:
                continue
            try:
                json.loads(jtext)
            except json.JSONDecodeError as exc:
                errors.append(
                    ValidationError(
                        "skill.json.invalid",
                        _rel(json_file, root),
                        f"invalid JSON: {exc}",
                    )
                )

    return errors


def _validate_placeholders(text: str, rel_path: str, errors: list[ValidationError]) -> None:
    pos = 0
    length = len(text)
    while pos < length:
        open_idx = text.find("{{", pos)
        close_idx = text.find("}}", pos)
        if open_idx == -1 and close_idx == -1:
            break
        if close_idx != -1 and (open_idx == -1 or close_idx < open_idx):
            errors.append(
                ValidationError(
                    "inject.placeholder.orphan_close",
                    rel_path,
                    f"unexpected closing '}}}}' at offset {close_idx}",
                )
            )
            pos = close_idx + 2
            continue
        next_close = text.find("}}", open_idx + 2)
        if next_close == -1:
            errors.append(
                ValidationError(
                    "inject.placeholder.unclosed",
                    rel_path,
                    f"unclosed '{{{{' starting at offset {open_idx}",
                )
            )
            break
        inner = text[open_idx + 2 : next_close]
        if "{{" in inner:
            errors.append(
                ValidationError(
                    "inject.placeholder.unclosed",
                    rel_path,
                    f"nested or unclosed '{{{{' starting at offset {open_idx}",
                )
            )
            pos = open_idx + 2
            continue
        ident = inner.strip()
        if not ident or not PLACEHOLDER_IDENT_RE.fullmatch(ident):
            errors.append(
                ValidationError(
                    "inject.placeholder.invalid_syntax",
                    rel_path,
                    f"invalid placeholder '{{{{{inner}}}}}' (only simple {{{{identifier}}}} allowed)",
                )
            )
        elif ident not in KNOWN_INJECT_VARS:
            errors.append(
                ValidationError(
                    "inject.placeholder.unknown_var",
                    rel_path,
                    f"unknown template variable {ident!r} (known: {sorted(KNOWN_INJECT_VARS)})",
                )
            )
        pos = next_close + 2


def validate_inject_templates(root: Path) -> list[ValidationError]:
    errors: list[ValidationError] = []
    for skill_dir in _discover_skill_dirs(root):
        inject_dir = skill_dir / "inject"
        if not inject_dir.exists() or inject_dir.is_symlink() or not inject_dir.is_dir():
            continue

        skill_md = skill_dir / "SKILL.md"
        skill_md_text = ""
        if skill_md.is_file() and not skill_md.is_symlink():
            try:
                skill_md_text = skill_md.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                skill_md_text = ""

        md_files = sorted(inject_dir.iterdir(), key=lambda p: p.name)
        total_bytes = 0
        found_md = 0

        for path in md_files:
            rel_path = _rel(path, root)
            if path.is_symlink():
                # Already reported by validate_skills, skip reading target
                continue
            if not path.is_file():
                errors.append(
                    ValidationError("inject.unexpected_entry", rel_path, "subdirectories are not allowed under inject/")
                )
                continue
            if not INJECT_FILENAME_RE.fullmatch(path.name):
                errors.append(
                    ValidationError(
                        "inject.filename.invalid",
                        rel_path,
                        f"inject filename {path.name!r} must match {INJECT_FILENAME_RE.pattern}",
                    )
                )
                continue
            found_md += 1

            text = _read_utf8_no_nul(
                path,
                root,
                nul_rule="inject.encoding.nul_byte",
                utf8_rule="inject.encoding.invalid_utf8",
                errors=errors,
            )
            if text is None:
                continue

            stripped = text.strip()
            if not stripped:
                errors.append(ValidationError("inject.empty", rel_path, "inject template must not be empty"))
                continue

            size_bytes = len(stripped.encode("utf-8"))
            total_bytes += size_bytes
            if size_bytes > MAX_INJECT_FILE_BYTES:
                errors.append(
                    ValidationError(
                        "inject.size.file_limit",
                        rel_path,
                        f"stripped UTF-8 size {size_bytes} bytes exceeds {MAX_INJECT_FILE_BYTES} bytes",
                    )
                )

            rel_in_skill = f"inject/{path.name}"
            if skill_md_text and rel_in_skill not in skill_md_text:
                errors.append(
                    ValidationError(
                        "inject.unreferenced",
                        rel_path,
                        f"{rel_in_skill!r} must be referenced in {_rel(skill_md, root)} to be synced",
                    )
                )

            _validate_placeholders(text, rel_path, errors)

        if found_md == 0:
            errors.append(
                ValidationError("inject.empty_dir", _rel(inject_dir, root), "inject/ directory contains no .md files")
            )
        if total_bytes > MAX_INJECT_TOTAL_BYTES:
            errors.append(
                ValidationError(
                    "inject.size.total_limit",
                    _rel(inject_dir, root),
                    f"total stripped inject size {total_bytes} bytes exceeds {MAX_INJECT_TOTAL_BYTES} bytes",
                )
            )

    return errors


def _extract_triggers(data: dict[str, Any]) -> set[str] | None:
    if "on" in data:
        raw = data["on"]
    elif True in data:
        # PyYAML 1.1 parses unquoted 'on:' as boolean True
        raw = data[True]
    else:
        return None
    if isinstance(raw, str):
        return {raw}
    if isinstance(raw, list):
        return {str(item) for item in raw if isinstance(item, str)}
    if isinstance(raw, dict):
        return {str(k) for k in raw.keys()}
    return None


def _check_permissions_mapping(
    perms: Any,
    rel_path: str,
    *,
    is_job: bool,
    errors: list[ValidationError],
) -> None:
    if not isinstance(perms, dict):
        rule = "workflow.job.permissions.not_read_only" if is_job else "workflow.permissions.invalid_type"
        errors.append(
            ValidationError(
                rule,
                rel_path,
                f"permissions must be a read-only mapping (got {perms!r})",
            )
        )
        return

    if not is_job and perms.get("contents") != "read":
        if perms.get("contents") in ALLOWED_PERMISSION_VALUES or "contents" not in perms:
            errors.append(
                ValidationError(
                    "workflow.permissions.contents_not_read",
                    rel_path,
                    f"top-level permissions must explicitly set contents: read (got {perms!r})",
                )
            )

    for scope, level in perms.items():
        if level not in ALLOWED_PERMISSION_VALUES:
            rule = "workflow.job.permissions.not_read_only" if is_job else "workflow.permissions.not_read_only"
            errors.append(
                ValidationError(
                    rule,
                    rel_path,
                    f"permission '{scope}: {level}' is not least-privilege read-only (allowed: read, none)",
                )
            )


def validate_workflows(root: Path) -> list[ValidationError]:
    errors: list[ValidationError] = []
    wf_dir = root / ".github" / "workflows"
    if not wf_dir.is_dir():
        errors.append(
            ValidationError(
                "workflow.missing",
                ".github/workflows",
                "missing .github/workflows directory with least-privilege CI workflow",
            )
        )
        return errors

    wf_files = sorted(
        [p for p in wf_dir.iterdir() if p.suffix in (".yml", ".yaml")],
        key=lambda p: p.name,
    )
    if not wf_files:
        errors.append(
            ValidationError(
                "workflow.missing",
                ".github/workflows",
                "no .yml/.yaml workflow files found under .github/workflows",
            )
        )
        return errors

    any_covers_required_triggers = False

    for wf_path in wf_files:
        rel_path = _rel(wf_path, root)
        if wf_path.is_symlink():
            errors.append(
                ValidationError("workflow.security.symlink", rel_path, "workflow file must not be a symlink")
            )
            continue

        text = _read_utf8_no_nul(
            wf_path,
            root,
            nul_rule="workflow.encoding.nul_byte",
            utf8_rule="workflow.encoding.invalid_utf8",
            errors=errors,
        )
        if text is None:
            continue

        try:
            data = yaml.safe_load(text)
        except yaml.YAMLError as exc:
            errors.append(ValidationError("workflow.yaml.invalid", rel_path, f"invalid YAML: {exc}"))
            continue

        if not isinstance(data, dict):
            errors.append(ValidationError("workflow.yaml.invalid", rel_path, "workflow root must be a YAML mapping"))
            continue

        triggers = _extract_triggers(data)
        if not triggers:
            errors.append(ValidationError("workflow.triggers.missing", rel_path, "workflow must define 'on:' triggers"))
        elif REQUIRED_WORKFLOW_TRIGGERS.issubset(triggers):
            any_covers_required_triggers = True

        # Top-level least-privilege permissions
        if "permissions" not in data:
            errors.append(
                ValidationError(
                    "workflow.permissions.missing",
                    rel_path,
                    "workflow must explicitly declare top-level 'permissions: { contents: read }'",
                )
            )
        else:
            _check_permissions_mapping(data["permissions"], rel_path, is_job=False, errors=errors)

        # Concurrency guard
        conc = data.get("concurrency")
        if conc is None:
            errors.append(
                ValidationError(
                    "workflow.concurrency.missing",
                    rel_path,
                    "workflow must declare top-level 'concurrency' with cancel-in-progress: true",
                )
            )
        elif (
            not isinstance(conc, dict)
            or not isinstance(conc.get("group"), str)
            or not conc["group"].strip()
            or conc.get("cancel-in-progress") is not True
        ):
            errors.append(
                ValidationError(
                    "workflow.concurrency.invalid",
                    rel_path,
                    "concurrency must set non-empty 'group' and 'cancel-in-progress: true'",
                )
            )

        # Jobs: timeout-minutes, job-level permissions, and untrusted run interpolation guard
        jobs = data.get("jobs")
        if not isinstance(jobs, dict) or not jobs:
            errors.append(ValidationError("workflow.jobs.missing", rel_path, "workflow must define non-empty 'jobs'"))
            continue

        for job_id, job_cfg in jobs.items():
            if not isinstance(job_cfg, dict):
                errors.append(
                    ValidationError("workflow.job.invalid", rel_path, f"job {job_id!r} must be a mapping")
                )
                continue

            if "permissions" in job_cfg:
                _check_permissions_mapping(job_cfg["permissions"], rel_path, is_job=True, errors=errors)

            if "timeout-minutes" not in job_cfg:
                errors.append(
                    ValidationError(
                        "workflow.job.timeout_missing",
                        rel_path,
                        f"job {job_id!r} must set 'timeout-minutes'",
                    )
                )
            else:
                timeout = job_cfg["timeout-minutes"]
                if (
                    isinstance(timeout, bool)
                    or not isinstance(timeout, int)
                    or timeout < 1
                    or timeout > MAX_WORKFLOW_TIMEOUT_MINUTES
                ):
                    errors.append(
                        ValidationError(
                            "workflow.job.timeout_invalid",
                            rel_path,
                            f"job {job_id!r} timeout-minutes must be an int in 1..{MAX_WORKFLOW_TIMEOUT_MINUTES} (got {timeout!r})",
                        )
                    )

            steps = job_cfg.get("steps")
            if isinstance(steps, list):
                for idx, step in enumerate(steps):
                    if not isinstance(step, dict):
                        continue
                    run_cmd = step.get("run")
                    if isinstance(run_cmd, str) and UNTRUSTED_GH_EXPR_RE.search(run_cmd):
                        errors.append(
                            ValidationError(
                                "workflow.security.untrusted_run_interpolation",
                                rel_path,
                                f"job {job_id!r} step #{idx + 1} interpolates untrusted github.event.* directly in 'run:'",
                            )
                        )

    if not any_covers_required_triggers:
        errors.append(
            ValidationError(
                "workflow.triggers.missing_required",
                ".github/workflows",
                "at least one workflow must trigger on both 'pull_request' and 'push'",
            )
        )

    return errors


def validate_repo(root: Path) -> list[ValidationError]:
    errors: list[ValidationError] = []
    errors.extend(validate_skills(root))
    errors.extend(validate_inject_templates(root))
    errors.extend(validate_workflows(root))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate supai-skills repository structure, templates, and CI workflows.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory (default: parent of scripts/).",
    )
    args = parser.parse_args(argv)

    root = args.root.resolve()
    errors = validate_repo(root)
    if errors:
        print(f"FAILED: {len(errors)} validation error(s) found under {root}:", file=sys.stderr)
        for err in errors:
            print(f"  - {err.format()}", file=sys.stderr)
        return 1

    skills = _discover_skill_dirs(root)
    print(f"OK: validated {len(skills)} skill(s) ({', '.join(s.name for s in skills)}), inject templates, and CI workflows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
