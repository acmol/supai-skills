"""Unit tests for scripts/validate_skills.py."""

from __future__ import annotations

import contextlib
import io
import os
from pathlib import Path
import tempfile
import unittest

from scripts.validate_skills import (
    MAX_DESCRIPTION_CHARS,
    MAX_INJECT_FILE_BYTES,
    MAX_INJECT_TOTAL_BYTES,
    ValidationError,
    main,
    validate_repo,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


def _write(path: Path, content: str | bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(content, bytes):
        path.write_bytes(content)
    else:
        path.write_text(content, encoding="utf-8")


def _make_valid_repo(root: Path) -> None:
    _write(
        root / "prompts" / "SKILL.md",
        "---\n"
        "name: prompts\n"
        "description: 平台提示词约定。\n"
        "version: 1.0.0\n"
        "---\n\n"
        "# prompts\n\n"
        "- [inject/report.md](inject/report.md)\n"
        "- [references/guide.md](references/guide.md)\n",
    )
    _write(
        root / "prompts" / "inject" / "report.md",
        "[平台约定·写报告] 格式 {{report_formats}}，图表 {{report_blocks}}，容器 {{report_containers}}。\n",
    )
    _write(
        root / "prompts" / "references" / "guide.md",
        "# Guide\n\nDetailed documentation.\n",
    )
    _write(
        root / "tavily" / "SKILL.md",
        "---\n"
        "name: tavily\n"
        "description: Tavily 联网搜索技能。\n"
        "---\n\n"
        "# Tavily\n\nBody.\n",
    )
    _write(root / "tavily" / "mcp.json", '{"mcpServers": {}}\n')
    _write(root / "tavily" / "skill.config.json", '{"config": []}\n')
    _write(
        root / ".github" / "workflows" / "ci.yml",
        "name: Skills Static Validation CI\n\n"
        "on:\n"
        "  pull_request:\n"
        "  push:\n"
        "    branches:\n"
        "      - master\n\n"
        "permissions:\n"
        "  contents: read\n\n"
        "concurrency:\n"
        "  group: skills-ci-${{ github.workflow }}-${{ github.ref }}\n"
        "  cancel-in-progress: true\n\n"
        "jobs:\n"
        "  validate:\n"
        "    runs-on: ubuntu-latest\n"
        "    timeout-minutes: 10\n"
        "    steps:\n"
        "      - uses: actions/checkout@v4\n"
        "      - run: python3 scripts/validate_skills.py\n",
    )


def _rules(errors: list[ValidationError]) -> set[str]:
    return {e.rule for e in errors}


class TestValidateSkills(unittest.TestCase):
    def test_valid_fixture_passes_with_zero_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            errors = validate_repo(root)
            self.assertEqual(errors, [])

    def test_real_repository_passes(self) -> None:
        errors = validate_repo(REPO_ROOT)
        self.assertEqual(errors, [], f"Real repository validation failed: {errors}")

    def test_cli_returns_zero_for_valid_and_nonzero_for_invalid(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            out_ok, err_ok = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out_ok), contextlib.redirect_stderr(err_ok):
                rc_ok = main(["--root", str(root)])
            self.assertEqual(rc_ok, 0)
            self.assertIn("OK: validated 2 skill(s)", out_ok.getvalue())

            _write(root / "prompts" / "SKILL.md", "# no frontmatter\n")
            out_bad, err_bad = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out_bad), contextlib.redirect_stderr(err_bad):
                rc_bad = main(["--root", str(root)])
            self.assertEqual(rc_bad, 1)
            self.assertIn("skill.frontmatter.missing", err_bad.getvalue())

    # --- SKILL.md frontmatter & structure ---

    def test_skill_missing_frontmatter_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(root / "tavily" / "SKILL.md", "# Tavily\n\nNo frontmatter.\n")
            self.assertIn("skill.frontmatter.missing", _rules(validate_repo(root)))

    def test_skill_invalid_yaml_frontmatter_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / "tavily" / "SKILL.md",
                "---\nname: [unclosed\ndescription: broken\n---\n# body\n",
            )
            self.assertIn("skill.frontmatter.invalid_yaml", _rules(validate_repo(root)))

    def test_skill_missing_required_fields_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(root / "tavily" / "SKILL.md", "---\nname: tavily\n---\n# body\n")
            self.assertIn("skill.frontmatter.description_required", _rules(validate_repo(root)))

            _write(root / "tavily" / "SKILL.md", "---\ndescription: desc\n---\n# body\n")
            self.assertIn("skill.frontmatter.name_required", _rules(validate_repo(root)))

    def test_skill_name_mismatch_with_directory_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / "tavily" / "SKILL.md",
                "---\nname: wrong-name\ndescription: ok\n---\n# body\n",
            )
            self.assertIn("skill.frontmatter.name_mismatch", _rules(validate_repo(root)))

    def test_skill_description_too_long_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            long_desc = "a" * (MAX_DESCRIPTION_CHARS + 1)
            _write(
                root / "tavily" / "SKILL.md",
                f"---\nname: tavily\ndescription: {long_desc}\n---\n# body\n",
            )
            self.assertIn("skill.frontmatter.description_too_long", _rules(validate_repo(root)))

    def test_skill_empty_body_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / "tavily" / "SKILL.md",
                "---\nname: tavily\ndescription: ok\n---\n   \n",
            )
            self.assertIn("skill.body.empty", _rules(validate_repo(root)))

    def test_skill_broken_relative_link_and_unreferenced_file_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(root / "prompts" / "references" / "orphan.md", "# Orphan\n")
            _write(
                root / "prompts" / "SKILL.md",
                "---\nname: prompts\ndescription: ok\n---\n"
                "- [inject/report.md](inject/report.md)\n"
                "- [references/guide.md](references/guide.md)\n"
                "- [references/missing.md](references/missing.md)\n",
            )
            rules = _rules(validate_repo(root))
            self.assertIn("skill.link.missing_target", rules)
            self.assertIn("skill.file.unreferenced", rules)

    def test_skill_invalid_json_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(root / "tavily" / "mcp.json", "{broken json")
            self.assertIn("skill.json.invalid", _rules(validate_repo(root)))

    def test_skill_symlink_rejected_for_path_traversal_safety(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            outside = root / "outside.md"
            _write(outside, "secret")
            os.symlink(outside, root / "prompts" / "references" / "escape.md")
            self.assertIn("skill.security.symlink", _rules(validate_repo(root)))

    # --- inject/*.md templates ---

    def test_inject_empty_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(root / "prompts" / "inject" / "report.md", "   \n\t\n")
            self.assertIn("inject.empty", _rules(validate_repo(root)))

    def test_inject_invalid_utf8_and_nul_byte_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(root / "prompts" / "inject" / "report.md", b"\xff\xfeinvalid")
            self.assertIn("inject.encoding.invalid_utf8", _rules(validate_repo(root)))

            _write(root / "prompts" / "inject" / "report.md", b"hello\x00world")
            self.assertIn("inject.encoding.nul_byte", _rules(validate_repo(root)))

    def test_inject_file_size_and_total_size_limits(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(root / "prompts" / "inject" / "report.md", "x" * (MAX_INJECT_FILE_BYTES + 1))
            self.assertIn("inject.size.file_limit", _rules(validate_repo(root)))

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            chunk = "a" * 1800
            for idx in range(3):
                name = f"part{idx}.md"
                _write(root / "prompts" / "inject" / name, chunk)
            _write(
                root / "prompts" / "SKILL.md",
                "---\nname: prompts\ndescription: ok\n---\n"
                "- inject/report.md\n- inject/part0.md\n- inject/part1.md\n- inject/part2.md\n"
                "- references/guide.md\n",
            )
            self.assertGreater(1800 * 3, MAX_INJECT_TOTAL_BYTES)
            self.assertIn("inject.size.total_limit", _rules(validate_repo(root)))

    def test_inject_unreferenced_in_skill_md_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(root / "prompts" / "inject" / "extra.md", "[平台约定] extra.\n")
            self.assertIn("inject.unreferenced", _rules(validate_repo(root)))

    def test_inject_template_placeholder_syntax_guards(self) -> None:
        bad_cases = [
            ("unclosed {{report_formats", "inject.placeholder.unclosed"),
            ("orphan report_formats}}", "inject.placeholder.orphan_close"),
            ("empty {{  }}", "inject.placeholder.invalid_syntax"),
            ("expression {{ report_formats + 1 }}", "inject.placeholder.invalid_syntax"),
            ("unknown {{nonexistent_var}}", "inject.placeholder.unknown_var"),
        ]
        for content, expected_rule in bad_cases:
            with self.subTest(content=content):
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    _make_valid_repo(root)
                    _write(root / "prompts" / "inject" / "report.md", content)
                    self.assertIn(expected_rule, _rules(validate_repo(root)))

    # --- .github/workflows/*.yml least-privilege & timeout guards ---

    def test_workflow_missing_directory_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            (root / ".github" / "workflows" / "ci.yml").unlink()
            self.assertIn("workflow.missing", _rules(validate_repo(root)))

    def test_workflow_missing_or_excessive_permissions_fails(self) -> None:
        # Missing top-level permissions
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / ".github" / "workflows" / "ci.yml",
                "name: CI\non:\n  pull_request:\n  push:\n    branches: [master]\n"
                "concurrency:\n  group: g\n  cancel-in-progress: true\n"
                "jobs:\n  validate:\n    runs-on: ubuntu-latest\n    timeout-minutes: 10\n"
                "    steps:\n      - run: echo ok\n",
            )
            self.assertIn("workflow.permissions.missing", _rules(validate_repo(root)))

        # Write permission at top-level
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / ".github" / "workflows" / "ci.yml",
                "name: CI\non:\n  pull_request:\n  push:\n    branches: [master]\n"
                "permissions:\n  contents: write\n"
                "concurrency:\n  group: g\n  cancel-in-progress: true\n"
                "jobs:\n  validate:\n    runs-on: ubuntu-latest\n    timeout-minutes: 10\n"
                "    steps:\n      - run: echo ok\n",
            )
            self.assertIn("workflow.permissions.not_read_only", _rules(validate_repo(root)))

        # String shorthand write-all
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / ".github" / "workflows" / "ci.yml",
                "name: CI\non:\n  pull_request:\n  push:\n    branches: [master]\n"
                "permissions: write-all\n"
                "concurrency:\n  group: g\n  cancel-in-progress: true\n"
                "jobs:\n  validate:\n    runs-on: ubuntu-latest\n    timeout-minutes: 10\n"
                "    steps:\n      - run: echo ok\n",
            )
            self.assertIn("workflow.permissions.invalid_type", _rules(validate_repo(root)))

        # Job-level privilege escalation
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / ".github" / "workflows" / "ci.yml",
                "name: CI\non:\n  pull_request:\n  push:\n    branches: [master]\n"
                "permissions:\n  contents: read\n"
                "concurrency:\n  group: g\n  cancel-in-progress: true\n"
                "jobs:\n  validate:\n    runs-on: ubuntu-latest\n    timeout-minutes: 10\n"
                "    permissions:\n      pull-requests: write\n"
                "    steps:\n      - run: echo ok\n",
            )
            self.assertIn("workflow.job.permissions.not_read_only", _rules(validate_repo(root)))

    def test_workflow_timeout_and_concurrency_guards(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / ".github" / "workflows" / "ci.yml",
                "name: CI\non:\n  pull_request:\n  push:\n    branches: [master]\n"
                "permissions:\n  contents: read\n"
                "jobs:\n  validate:\n    runs-on: ubuntu-latest\n"
                "    steps:\n      - run: echo ok\n",
            )
            rules = _rules(validate_repo(root))
            self.assertIn("workflow.concurrency.missing", rules)
            self.assertIn("workflow.job.timeout_missing", rules)

        # Boolean timeout (isinstance(True, int) pitfall) or > 30 minutes
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / ".github" / "workflows" / "ci.yml",
                "name: CI\non:\n  pull_request:\n  push:\n    branches: [master]\n"
                "permissions:\n  contents: read\n"
                "concurrency:\n  group: g\n  cancel-in-progress: true\n"
                "jobs:\n  validate:\n    runs-on: ubuntu-latest\n    timeout-minutes: 90\n"
                "    steps:\n      - run: echo ok\n",
            )
            self.assertIn("workflow.job.timeout_invalid", _rules(validate_repo(root)))

    def test_workflow_triggers_and_script_injection_guard(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / ".github" / "workflows" / "ci.yml",
                "name: CI\non:\n  workflow_dispatch:\n"
                "permissions:\n  contents: read\n"
                "concurrency:\n  group: g\n  cancel-in-progress: true\n"
                "jobs:\n  validate:\n    runs-on: ubuntu-latest\n    timeout-minutes: 10\n"
                "    steps:\n      - run: echo ${{ github.event.pull_request.title }}\n",
            )
            rules = _rules(validate_repo(root))
            self.assertIn("workflow.triggers.missing_required", rules)
            self.assertIn("workflow.security.untrusted_run_interpolation", rules)

    def test_skill_path_traversal_link_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / "tavily" / "SKILL.md",
                "---\nname: tavily\ndescription: ok\n---\n- [escape](../README.md)\n",
            )
            self.assertIn("skill.link.path_traversal", _rules(validate_repo(root)))

    def test_workflow_boolean_timeout_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / ".github" / "workflows" / "ci.yml",
                "name: CI\non:\n  pull_request:\n  push:\n    branches: [master]\n"
                "permissions:\n  contents: read\n"
                "concurrency:\n  group: g\n  cancel-in-progress: true\n"
                "jobs:\n  validate:\n    runs-on: ubuntu-latest\n    timeout-minutes: true\n"
                "    steps:\n      - run: echo ok\n",
            )
            self.assertIn("workflow.job.timeout_invalid", _rules(validate_repo(root)))

    def test_skill_optional_metadata_guards(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            _write(
                root / "tavily" / "SKILL.md",
                "---\n"
                "name: tavily\n"
                "description: ok\n"
                "category: '<script>'\n"
                "tags: [a, b, c, d, e, f, g, h, i]\n"
                "---\n# body\n",
            )
            rules = _rules(validate_repo(root))
            self.assertIn("skill.frontmatter.category_invalid", rules)
            self.assertIn("skill.frontmatter.tags_invalid", rules)


if __name__ == "__main__":
    unittest.main()
