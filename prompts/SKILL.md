---
name: prompts
description: supai 平台提示词类约定（Agent 行为规范）。向用户提问、需要用户做选择或确认时必须先读：优先用 ask_user_question 卡片（多个问题合并成一张、能给选项就给选项、默认带“其他”），是/否用 confirm，而不是让用户打字回答。写报告（publish_report）前先读：用 format=markdown，结论先行、说人话、多配图（流程图 / 数据条 / 对比表），长内容折叠。
---

# prompts：平台提示词类说明

平台希望所有 Agent 遵守的行为约定，按主题一个文件。管理员改本仓库的文件并在 Web 技能页点“立即同步”后，不用重启服务即生效。

## 索引

| 主题 | 简短版（平台自动注入 say 模式每条消息） | 完整说明 |
|---|---|---|
| 向用户提问、让用户选择或确认 | [inject/ask-user.md](inject/ask-user.md) | [references/asking-the-user.md](references/asking-the-user.md) |
| 写给用户看的报告（publish_report）：结论先行、说人话、多图 | [inject/report.md](inject/report.md) | [references/writing-reports.md](references/writing-reports.md) |
| 火山云 / 宿主机 / 部署 / 环境类需求：先查地图，不要找用户，问也只问一次并记下 | [inject/environment.md](inject/environment.md) | [references/environment-map.md](references/environment-map.md) |
| 修 bug / 定位问题：不能保证 100% 修好，就同时加诊断日志，并写明再出现时怎么查 | （随研发流提示注入，见 dev_flow.DIAG_RULE） | [references/fixing-with-diagnostics.md](references/fixing-with-diagnostics.md) |
| 修 bug 必须有真实复现证据：真实日志、修复前测试真会红、真实 / 合成数据说明，验收证据不足就打回 | （随研发流提示注入，见 dev_flow.REPRO_EVIDENCE_RULE） | [references/bugfix-real-evidence.md](references/bugfix-real-evidence.md) |
| 标准研发流程 = workflow 模板 standard-dev：含真机不卡验收/不弹决策卡与测透无头浏览器等 AI 可测铁律（#733） | （随研发流提示注入，见 dev_flow.NAME_RULE / INDEP_ACCEPT_RULE） | [references/standard-dev-flow.md](references/standard-dev-flow.md) |
| 配置优先放后台：运行时开关 / 数值存库，环境变量只作回退 | [inject/configuration.md](inject/configuration.md) | [references/runtime-configuration.md](references/runtime-configuration.md) |
| 用户问同路 / 平台有哪些功能、页面、APP、Agent 能力，或怎么提需求 / 反馈 | [inject/help.md](inject/help.md) | 技能 supai-help（references/site-map、app、agent-tools、feedback） |
| 用户要给别的用户 / 好友发消息（“发给 1760 / 小王”） | [inject/social.md](inject/social.md) | 工具 social_list_friends(q) / social_send_message(to_friend) 的说明 |

## 约定（给维护者）

- `inject/*.md`：**短**（每个 ≤2KB、全部合计 ≤5KB，超出的会被平台跳过并记错误日志），平台读取后拼进 say 模式每条消息的提示。
- `references/*.md`：详细说明，Agent 按需读取，不自动注入。
- 新增主题：加一对文件并在上表登记。**文件必须在本文件里被引用，否则不会被同步进平台。**
