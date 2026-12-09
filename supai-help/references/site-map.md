# 网站有哪些页面（自动生成，勿手改）

由 `scripts/gen_help_features.py` 从 `supai.web.pages.PAGES` 生成；新增页面必须同步说明。入口都在网站 `/web/` 下，首页顶部/“更多”菜单可进入。

| 页面 | 路径 | 做什么 | 谁能用 |
|---|---|---|---|
| 首页 / Task 列表 | `/web/` | 新建 Task、看和 Agent 的对话、发语音、用聊天命令、处理待办与审批 | 所有人 |
| 下载 | `/web/downloads` | 下载 Android App、查看下载文件与用量入口 | 所有人 |
| 连接器 | `/web/connectors` | 连接 GitHub 等外部账号，管理授权 | 所有人 |
| 报告 | `/web/reports` | Agent 发布的报告与交付验收（通过/退回）、评论 | 所有人 |
| 我的技能 | `/web/skills` | 查看与管理自己的 Agent 技能 | 所有人 |
| 技能商店 | `/web/skill-store` | 浏览并安装平台技能 | 所有人 |
| 项目与目标 | `/web/goals` | 项目看板、目标阶段、验收；也是“提需求”落地的地方 | 所有人 |
| 效能 | `/web/efficiency` | Task 与目标的效率、成本统计 | 所有人 |
| 好友 | `/web/friends` | 好友与分享 | 所有人 |
| 服务管理 | `/web/services-admin` | 平台服务的管理与状态 | 管理员 |
| Runner 供应商 | `/web/runner-providers` | Agent 运行引擎的供应商与账号配置 | 管理员 |
| 模型供应商 | `/web/providers` | 模型供应商与可见性配置 | 管理员 |
| 社交报告 | `/web/social-reports` | 站内报告的分享与社交视图 | 所有人 |
| 服务 | `/web/services` | 平台提供的服务入口 | 所有人 |
| 个人助理 | `/web/assistant` | 与个人助理对话 | 所有人 |
| 角色 | `/web/roles` | 创建与切换 Agent 角色/身份 | 所有人 |
| 组织 | `/web/orgs` | 组织与成员管理 | 所有人 |
| 个人资料 | `/web/profile` | 昵称、头像、登录方式等 | 所有人 |
| 授权 | `/web/grants` | 查看与撤销给 Agent 的授权 | 所有人 |
| 站点 | `/web/sites` | Agent 发布的站点与分享广场 | 所有人 |
| 体验监控 | `/web/perf` | 页面耗时与体验监控 | 管理员 |
| 用量与积分 | `/web/usage` | 模型用量、积分 | 所有人 |
| 反馈 | `/web/feedback` | 提需求、报 bug，查看自己提交的反馈与处理结果 | 所有人 |
| 运营后台 | `/web/operations` | 管理员看反馈列表并“加入目标”、处理其他运营事项 | 管理员 |
| Task 调试 | `/web/task-debug` | 查看 Task 运行细节，排查问题 | 管理员 |
