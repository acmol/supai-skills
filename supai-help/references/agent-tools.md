# Agent 有哪些平台工具（自动生成，勿手改）

由 `scripts/gen_help_features.py` 从 Agent 实际拿到的 OpenAPI 目录生成（已排除的管理员/敏感接口不在其中，例如读反馈原文）。

| 工具 | 作用 |
|---|---|
| `account_models_web_api_models_accounts__aid__models_get` | Account Models |
| `account_status_web_api_me_account_get` | Account Status |
| `acquire_test_env` | 登记使用测试环境并排队：轮到时平台自动部署你指定的分支，部署成功 / 失败都会通知你的 Task（仅管理员或管理员指定的用户） |
| `add_auto_repo_web_api_auto_repos_post` | Add Auto Repo |
| `add_comment_web_api_reports__token__comments_post` | Add Comment |
| `add_goal_artifact` | 登记一条证据 / 产出指针到目标 |
| `add_goal_dependency` | 添加依赖：本目标依赖于另一个目标（项目成员均可，两个目标都须可见；禁止自依赖和环路；记入时间线）。依赖未完成时本目标显示“被阻塞”，主控不自动派发 |
| `add_my_copilot_account` | 用属主已连接的 GitHub 添加属主自己的 Copilot 账号（无需提权，不接收令牌） |
| `add_my_model_account` | 添加属主自己的模型账号：用平台已有供应商填自己的 Key，或自定义网关（无需提权） |
| `add_project_member` | 把一个用户加入项目（分享，所有者） |
| `add_report_folder_viewer` | Add Grant |
| `admin_access_audit` | [管理员] 管理员访问他人 Task 的审计记录（谁、何时、哪个 Task、经由网页 / Agent） |
| `admin_account_deletions_web_api_admin_account_deletions_get` | Admin Account Deletions |
| `admin_add_points` | [管理员] 给某人加（或扣）积分，必须写原因，留审计 |
| `admin_announcement_create` | Admin Announcement Create |
| `admin_announcement_withdraw` | Admin Announcement Withdraw |
| `admin_announcements_list` | Admin Announcements |
| `admin_billing` | [管理员只读] 收款配置、Stripe 就绪状态（测试 / 正式模式，不含密钥）、最近 webhook 事件与付款 |
| `admin_clear_git_cache` | [管理员] 清空全部克隆缓存 |
| `admin_connector_credential_delete` | Delete Credential |
| `admin_connector_credential_set` | Set Credential |
| `admin_connector_credentials_list` | List Credentials |
| `admin_connector_migrate` | Admin Migrate |
| `admin_connector_set` | Admin Set |
| `admin_connector_storage` | Admin Storage |
| `admin_connector_storage_switch` | Admin Storage Switch |
| `admin_connectors_list` | Admin List |
| `admin_create_account` | [需提权 provider_admin] 创建模型账号（可带 Key；Key 只写不读） |
| `admin_create_provider` | [需提权 provider_admin] 创建模型供应商 |
| `admin_delete_env_web_api_admin_env__name__delete` | Admin Delete Env |
| `admin_delete_git_cache_repo` | [管理员] 删除一个缓存仓库（只影响速度，不影响任何 Task 里已克隆的代码） |
| `admin_deploy_logs_web_api_admin_deploy__restart_id__logs_get` | Admin Deploy Logs |
| `admin_deploy_record_web_api_admin_deploy__restart_id__get` | Admin Deploy Record |
| `admin_deploy_status_web_api_admin_deploy_get` | Admin Deploy Status |
| `admin_diag_audit` | [管理员只读诊断] 谁在什么时候查过哪些诊断接口（审计记录） |
| `admin_diag_monitors` | [管理员只读诊断] 各 Task 的 status monitor 是否存活、上次运行与失败次数 |
| `admin_diag_overview` | [管理员只读诊断] 平台总览：部署版本、数据库迁移状态、Task / Runner / monitor 计数、stop hook 24h 统计 |
| `admin_diag_run_alerts` | [管理员只读诊断] 执行告警面板：最近一段时间的模型额度 / 限流错误、失败阶段、最慢阶段、卡住的 Task |
| `admin_diag_session` | [管理员只读诊断] 会话级汇总：同一根下所有 Task 的执行次数、各阶段耗时中位数与最大值、失败阶段、模型错误统计 |
| `admin_diag_stalls` | [管理员只读诊断] 卡住的 Task 列表：正在运行但最近一次执行超过阈值仍未结束，附原因判定 |
| `admin_diag_stop_hook` | [管理员只读诊断] stop hook 判定轨迹与 24h 统计（可按 Task 过滤） |
| `admin_diag_task` | [管理员只读诊断] 单个 Task 的诊断：状态、Runner（心跳 / 漂移）、状态变更事件、monitor、stop hook 判定轨迹 |
| `admin_diag_task_debug` | [管理员只读诊断] Task 调试页数据：每次执行（run）的分阶段耗时、卡住原因判定（额度 / 工作区或节点 / 模型错误 / Runner 沉默） |
| `admin_diag_tasks` | [管理员只读诊断] 列出 Task 状态（可按 state 过滤、只看有 last_error 的） |
| `admin_disk_status` | Admin Disk Status |
| `admin_elastic_node_config` | Configure |
| `admin_elastic_node_mode` | Set Mode |
| `admin_elastic_node_status` | Status |
| `admin_env_encryption_run` | Run |
| `admin_env_encryption_status` | Status |
| `admin_get_deploy_settings` | [管理员只读] 部署参数：保留的旧平台版本数（默认 1）与磁盘阈值（按可用 GB：告警 8 / 拦截部署 6 / GC 目标 8） |
| `admin_get_runtime_settings` | [管理员只读] 平台并发、主控目标数与任务回收参数：有效值、环境回退值、来源及审计 |
| `admin_get_testenv_users` | [管理员只读] 测试环境使用者名单：除管理员外允许 acquire_test_env 的用户 open_id |
| `admin_get_voice_call_tuning` | [管理员只读] 语音通话音量参数：手机增益 client_boost_mb（0–3000，默认 1000）、服务端增益 tts_gain、TTS 自带音量 tt |
| `admin_git_cache` | [管理员只读] 克隆缓存：开关、名单与上限、已缓存仓库（大小 / 最近使用 / 次数）、总占用 |
| `admin_host_saturation` | Admin Host Saturation |
| `admin_k8s_capacity` | Capacity |
| `admin_k8s_capacity_config` | Set Capacity Config |
| `admin_k8s_drain` | Drain |
| `admin_k8s_drain_list` | Drain List |
| `admin_list_feature_flags` | [管理员只读] 功能开关列表：每个开关的当前值、默认值、环境变量值、来源（admin / env / default）、修改人与时间，及最近的修改记录 |
| `admin_models_overview` | [需提权 provider_admin] 查看供应商、账号和 platform_provider 配置（不含 Key） |
| `admin_official_web_api_admin_sites__site_id__official_post` | Admin Official |
| `admin_ops_run` | [管理员] 立刻跑一轮：取模型代理用量样本、判断告警并通知管理员（同样受冷却限制），返回各步结果 |
| `admin_ops_settings` | [管理员] 运行告警设置：各阈值、冷却、窗口、是否允许内网免登录抓取 /metrics、静音的规则（含审计） |
| `admin_ops_status` | [管理员只读] 运行状态与告警：outbox 积压、controller 心跳、磁盘、上游模型 401/403 与费用，以及每条告警规则当前是否触发、阈值、已持 |
| `admin_ops_update_settings` | [管理员] 修改运行告警设置，保存后下一轮立即生效，无需重启；整体校验，失败不写入 |
| `admin_org_get` | Admin Get |
| `admin_org_list` | Admin List |
| `admin_org_suspend` | Admin Suspend |
| `admin_org_unsuspend` | Admin Unsuspend |
| `admin_overview_web_api_admin_sites_get` | Admin Overview |
| `admin_perf_alerts` | [管理员只读] 性能 bad case 告警列表（未恢复的在前），含登记的目标号 |
| `admin_perf_api_versions` | [管理员只读] 每个接口最近一个版本（commit）对比上一个版本：P95、每请求 SQL 条数、请求量、变化百分比；变慢的排最前，并带部署时间点 |
| `admin_perf_reviews` | [管理员只读] 定期回顾记录：每个回顾周期各指标 p95 与上周期对比、最差对象 |
| `admin_perf_route_versions` | [管理员只读] 一个接口按 commit 分段的响应时间（p50 / p95 / 最差分钟 p95 / 每请求 SQL 条数 / 请求量 / 起止时间），按时间 |
| `admin_perf_run` | [管理员] 立刻跑一轮监控（路由汇总 + 语音队列 + 阈值判断 + 告警），返回各步结果 |
| `admin_perf_series` | [管理员只读] 某指标 + 对象的趋势：按分桶的 n / p50 / p95 / 最大值，带窗口内的部署时间点（deploys） |
| `admin_perf_settings` | [管理员] 性能监控设置：探测间隔、阈值、冷却、探测目标、公网 IP 等（含审计） |
| `admin_perf_summary` | [管理员只读] 体验指标概览：每个指标 / 对象在窗口内的次数、p50、p95、最大值、最新值、阈值与各分段均值（慢在哪一段） |
| `admin_perf_update_settings` | [管理员] 修改性能监控设置，保存后下一轮立即生效，无需重启；整体校验，失败不写入 |
| `admin_points` | [管理员只读] 积分配置、各成本项倍率、每个用户的余额、最近加分与修改记录 |
| `admin_providers_check` | [需提权 platform_admin] 检查 Provider 当前生效配置（live=true 真连） |
| `admin_providers_events` | [需提权 platform_admin] Provider 配置变更审计 |
| `admin_providers_get` | [需提权 platform_admin] 单个 Provider 的配置状态 |
| `admin_providers_list` | [需提权 platform_admin] 平台 Provider 配置列表（对象存储、短信） |
| `admin_providers_reset` | [需提权 platform_admin] 清除 Provider 的已保存配置（回退到环境变量） |
| `admin_providers_set` | [需提权 platform_admin] 保存 Provider 配置（密钥只写不读） |
| `admin_refresh_account_models` | [需提权 provider_admin] 用账号的 Key 查询供应商支持的模型并合并进模型目录（新模型默认不勾选） |
| `admin_restore_web_api_admin_sites__site_id__restore_post` | Admin Restore |
| `admin_review_web_api_admin_sites__site_id__review_post` | Admin Review |
| `admin_runner_providers_check` | Check Provider |
| `admin_runner_providers_clear_credential` | Clear Credential |
| `admin_runner_providers_create` | Create Provider |
| `admin_runner_providers_delete` | Delete Provider |
| `admin_runner_providers_events` | List Events |
| `admin_runner_providers_get` | Get Provider |
| `admin_runner_providers_list` | List Providers |
| `admin_runner_providers_pin_task` | Pin Task |
| `admin_runner_providers_pin_user` | Pin User |
| `admin_runner_providers_pins` | List Pins |
| `admin_runner_providers_set_credential` | Set Credential |
| `admin_runner_providers_set_default` | Set Default |
| `admin_runner_providers_update` | Update Provider |
| `admin_scope_web_api_admin_sites__site_id__scopes__scope__post` | Admin Scope |
| `admin_scopes_web_api_admin_sites_scopes_get` | Admin Scopes |
| `admin_services_audit` | Admin Audit |
| `admin_services_create` | Admin Create |
| `admin_services_list` | Admin List |
| `admin_services_overview` | Admin Overview |
| `admin_services_publish` | Admin Publish |
| `admin_services_report_get` | Admin Report |
| `admin_services_report_handle` | Admin Report Handle |
| `admin_services_reports` | Admin Reports |
| `admin_services_review_queue` | Review Queue |
| `admin_services_stats` | Admin Stats |
| `admin_services_suspend` | Admin Suspend |
| `admin_services_update` | Admin Update |
| `admin_set_account_enabled` | [需提权 provider_admin] 启用 / 停用模型账号 |
| `admin_set_account_models` | [需提权 provider_admin] 勾选账号可用的模型，并可手动添加 / 删除模型 id |
| `admin_set_billing_config` | [管理员] 修改收款配置（开关、币种、积分包、月订阅、支付方式）；只改给出的字段，立即生效，无需重启，留审计 |
| `admin_set_cooling_days_web_api_admin_account_deletions_cooling_days_put` | Admin Set Cooling Days |
| `admin_set_deploy_settings` | [管理员] 设置部署参数；只改请求里给出的字段，null 恢复该项默认；下一次部署 / 下一轮 GC 起生效，无需重启 |
| `admin_set_env_web_api_admin_env__name__put` | Admin Set Env |
| `admin_set_feature_flag` | [管理员] 开 / 关一个功能开关（立即写库，各进程几秒内生效，无需重启）；enabled=null 删除后台设置 |
| `admin_set_git_cache_settings` | [管理员] 修改克隆缓存名单与上限（写库，立即生效，无需重启）；总开关在功能开关 git_cache |
| `admin_set_platform_provider` | [需提权 provider_admin] 配置默认供应商顺序和 platform_provider |
| `admin_set_points_config` | [管理员] 修改积分配置（开关、赠送额度、各成本项倍率）；只改给出的字段，立即生效，无需重启 |
| `admin_set_runtime_settings` | [管理员] 修改运行时任务参数：保存提交后立即生效，无需重启；只改给出的字段，null 恢复环境值 |
| `admin_set_testenv_users` | [管理员] 设置测试环境使用者名单（整体替换）；管理员本来就可以用，不必列入 |
| `admin_set_usage_quota` | [管理员] 设置每人每月美元额度（0 = 关闭）。只用于 80% / 100% 提醒，不会拦截任何调用；立即生效，无需重启 |
| `admin_set_user_daily_points` | [管理员] 设置某人自己的每日赠送积分（留空 = 默认，0 = 当天无赠送），留审计 |
| `admin_set_voice_call_tuning` | [管理员] 设置语音通话音量参数；只改给出的字段，null 恢复该项；下一通通话起生效，无需重启 |
| `admin_settings_web_api_admin_sites_settings_put` | Admin Settings |
| `admin_social_report_handle` | Handle Report |
| `admin_social_reports` | List Reports |
| `admin_takedown_web_api_admin_sites__site_id__takedown_post` | Admin Takedown |
| `admin_turn_latency` | [管理员只读] 回合延迟分布：每轮 排队 / 首个 say / 总耗时 / prompt 字符数 的 p50、p95、最大值，按小时分桶，附最慢回合 |
| `admin_update_account` | [需提权 provider_admin] 修改模型账号（可换 Key；Key 只写不读） |
| `admin_update_provider` | [需提权 provider_admin] 修改模型供应商（改地址 / 认证方式会清空其下的 Key） |
| `admin_usage_platform` | [管理员只读] 平台自身的模型调用（如语音整理、自动命名）按用途 / 模型汇总的 token；只有 token，没有美元成本 |
| `admin_usage_quota` | [管理员只读] 每人每月美元额度（0 = 关闭）与最近的修改记录 |
| `admin_usage_reconcile` | [管理员只读] 对账：账本里各来源在窗口内的行数 / token / 成本合计，以及成本未知的行数 |
| `admin_user_moderation_log` | Admin User Moderation Log |
| `admin_user_search` | Admin User Search |
| `admin_user_suspend` | Admin User Suspend |
| `admin_user_unsuspend` | Admin User Unsuspend |
| `admin_users_web_api_admin_users_get` | Admin Users |
| `admin_verify_account` | [需提权 provider_admin] 测试平台级账号能否连通（只调用管理员审核过地址的账号） |
| `admin_volc_billing` | [管理员只读] 火山引擎账户余额、本月账单合计、VKE(K8s) 相关费用；未配置 / 失败时 state 为 unconfigured / unavailab |
| `all_usage_web_api_models_usage_all_get` | 管理员：所有人所有 Task 的模型代理用量 |
| `allow_scope_web_api_sites__site_id__scopes__scope__put` | Allow Scope |
| `allowlist_add_web_api_admin_phone_allowlist_post` | Allowlist Add |
| `allowlist_get_web_api_admin_phone_allowlist_get` | Allowlist Get |
| `allowlist_remove_web_api_admin_phone_allowlist_remove_post` | Allowlist Remove |
| `answer_goal_decision` | 答复决策项（选一个选项和 / 或写文字；只有提出者本人或项目所有者）。用户在 Web 目标页直接答复。Agent 代答：当本轮输入是属主本人的消息（非 untr |
| `assign_goal` | 指派（或取消）目标负责人，须是项目成员 |
| `audit_web_api_models_accounts__aid__audit_get` | Audit |
| `call_site_api` | 以你本人身份调用你关注的站点的一个已声明接口 |
| `cancel_account_deletion_web_api_me_account_delete_cancel_post` | Cancel Account Deletion |
| `change_goal_tags` | 给目标加 / 删标签（项目成员均可，记入时间线） |
| `chat_with_role` | 在我和这个角色的私聊里说一句话：交给该对话框的分配者（没有就创建一个）；分配者只接活派活，具体工作派成它名下的子 Task。返回分配者 Task 编号，子 Ta |
| `check_account_web_api_models_accounts__aid__check_post` | Check Account |
| `claim_goal` | 认领一个还没有负责人的目标 |
| `clear_task_model` | 清除调用方 Task 级的模型设置（改回自动；下次 Runner 启动生效） |
| `close_goal_decision` | 关闭决策项：主控按用户的答复处理完后调用（已决策 → 已关闭），或撤回不再需要的待决策项；重复关闭返回成功 |
| `comment_goal` | 给目标加评论 |
| `compile_project_check_rules` | 重新编译：用平台小模型把项目的检查提示词编译成“各触发条件下主控做什么”（项目成员；每项目每小时最多 10 次，相邻两次至少隔 10 秒；没启用模型 / 失败  |
| `configure_github_inbound` | 配置“GitHub Actions 触发平台 Task”（反向 Connector）：仓库、以谁的身份、action 列表 |
| `connect_connector` | 为本 Task 的发起用户发起某个外部服务（Connector）的授权连接，把说明发到 Task 会话 |
| `connect_github` | 同 connect_connector（provider=github），为本 Task 的发起用户发起 GitHub 连接 |
| `contacts_get` | Get Contacts |
| `count_web_api_notifications_count_get` | Count |
| `create_account_web_api_models_accounts_post` | Create Account |
| `create_billing_checkout` | 发起充值 / 订阅结账：只记一条会话并立即返回 session_id，随后轮询 GET /billing/sessions/{id} 拿 Stripe 付款链接 |
| `create_billing_portal` | 管理订阅 / 付款方式 / 发票：同样先返回 session_id，轮询拿 Stripe 客户门户链接（需要至少付过一次款） |
| `create_chat_report_web_api_tasks__no__chat_report_post` | Create Chat Report |
| `create_goal` | 创建目标（只需 project_id + title + description；template / tags / priority / assignee 都 |
| `create_invite_codes_web_api_admin_invite_codes_post` | Create Invite Codes |
| `create_milestone` | 创建里程碑（只分组目标，没有 workflow） |
| `create_my_timer_web_api_timers_post` | 新建一个 new_task 定时任务（挂在我的 Web / 私聊主对话下，可选单独指定模型账号与模型） |
| `create_own_account_web_api_models_my_accounts_post` | Create Own Account |
| `create_project` | 创建项目（默认只有自己能看到，之后可加成员分享） |
| `create_provider_web_api_models_providers_post` | Create Provider |
| `create_report_folder` | Create Folder |
| `create_role` | 创建角色（一个由我管理的隔离虚拟用户）；角色不能再创建角色 |
| `create_task_folder_web_api_task_folders_post` | 新建 Task 文件夹 |
| `create_task_web_api_tasks_post` | Create Task |
| `create_task_with_files` | 创建子 Task，并把容器内文件作为它第一条消息的附件 |
| `create_task_with_files_web_api_tasks_with_files_post` | 创建 Task 并附带文件（multipart） |
| `create_timer` | 创建定时任务：按 crontab 到点每次新建一个独立 Task 执行提示词（同飞书 /timer add） |
| `delegate_elevation` | 把自己已获批准的提权分组转授给自己的子 Task（不用再让用户批；不超过你自己的范围与期限） |
| `delete_auto_repo_web_api_auto_repos__owner___name__delete` | Delete Auto Repo |
| `delete_env_web_api_tasks__no__env__name__delete` | Delete Env |
| `delete_global_env` | 删除 Admin 全局级环境变量（仅管理员） |
| `delete_goal` | 删除目标（软删除）：只有目标创建者或项目所有者能删；目标从列表、搜索、标签和主控检查清单中消失，时间线 / 文件留作审计；关联的 Task 不删，只解除关联。返 |
| `delete_goal_file` | 删除目标文件 |
| `delete_milestone` | 删除里程碑（其下目标保留） |
| `delete_my_copilot_account` | 撤销（删除）属主自己的一个 Copilot 账号；正在用它的 Runner 会被停止 |
| `delete_my_model_account` | 撤销（删除）属主自己的一个模型账号，Key 一并销毁 |
| `delete_my_timer_web_api_timers__timer_id__delete` | 删除我的一个定时任务 |
| `delete_own_account_web_api_models_my_accounts__aid__delete` | Delete Own Account |
| `delete_report` | 删除我的一个报告（链接立即失效） |
| `delete_report_folder` | Delete Folder |
| `delete_report_web_api_reports__token__delete` | Delete Report |
| `delete_role` | 删除角色（连同它的虚拟用户账号） |
| `delete_role_memory` | 创建者删除角色的一条共享记忆 |
| `delete_task_env` | 删除 Task 的环境变量 |
| `delete_task_folder_web_api_task_folders__folder_id__delete` | 删除 Task 文件夹（里面的 Task 保留，仍是收藏） |
| `delete_timer` | 删除本会话的一个定时任务（同飞书 /timer del） |
| `delete_user_env` | 删除我的用户级环境变量 |
| `delete_user_env_web_api_user_env__name__delete` | Delete User Env |
| `delete_web_api_github_inbound__hook_id__delete` | Delete |
| `delete_workflow` | 删除一个模板的所有版本；已创建的实例保留自己的模板快照，不受影响（untrusted 轮次 403） |
| `disable_invite_code_web_api_admin_invite_codes__code_id__disable_post` | Disable Invite Code |
| `disconnect_connector` | Disconnect |
| `dismiss_task_acceptance_web_api_tasks__no__acceptance__acceptance_id__dismiss_post` | 忽略“等待你验收”提醒（按用户持久化） |
| `dismiss_task_error_web_api_tasks__no__error_delete` | 忽略 Task 的“最近一次执行出错”提示 |
| `download_attachment` | 下载用户发来的附件 |
| `download_attachment_web_api_tasks__no__attachments__att_id__get` | Download Attachment |
| `download_file` | 下载 send_file 发送过的文件 |
| `download_file_web_api_tasks__no__files__file_id__get` | Download File |
| `draft_complete_web_api_voice_drafts_complete_post` | Draft Complete |
| `draft_upload_url_web_api_voice_drafts_upload_url_post` | Draft Upload Url |
| `edit_report_content` | Edit Report Content |
| `enable_invite_code_web_api_admin_invite_codes__code_id__enable_post` | Enable Invite Code |
| `export_my_data_web_api_me_data_export_get` | Export My Data |
| `follow_site_web_api_sites__site_id__follow_post` | Follow Site |
| `force_goal_state` | 强制设置目标状态：绕过转移边、检查与必需产出（项目所有者 / 负责人 / 创建者）；记 forced 审计事件 |
| `fork_task` | 从 Task 的某条消息处 fork 出一个带上下文的新 Task（共用或拷贝工作区） |
| `fork_task_web_api_tasks__no__fork_post` | Fork Task |
| `get_agent_disabled_ops` | [需提权 platform_admin] 读取管理员禁用的 Agent 可提权操作，及全部可提权操作 |
| `get_assistant` | 私人助理聊天框的入口信息（即我的主控 Task 编号与状态；create=false 时只查询不创建；功能被管理员关闭时 404） |
| `get_background_web_api_tasks__no__background_get` | Get Background |
| `get_billing_session` | 结账 / 门户会话状态：pending（稍等再查）/ ready（用 url 打开）/ failed（error 是原因）；只能查自己的 |
| `get_binding_web_api_sites__site_id__binding_get` | Get Binding |
| `get_brand_settings` | [需提权 platform_admin] 读取品牌名设置（中文名 / 英文名 / 宣传语 / 展示域名）与审计 |
| `get_connector_flow` | Flow |
| `get_deploy_status` | 查询部署状态：当前运行的分支和 commit、最近几次部署（状态、起止时间、错误摘要）（仅管理员） |
| `get_efficiency_metrics` | 效能汇总（只读）：近 days 天内完成的 Task 数、目标从创建到完成的周期时间（均值 / 中位数 / P90，按优先级分组）、Agent 完成占比（无人工 |
| `get_elevation_status` | 查看本 Task 的提权申请 / 授权状态和可申请的能力分组 |
| `get_extra_skill_version_web_api_skills_extra__skill_id__versions__version_id__get` | Get Extra Skill Version |
| `get_extra_skills_web_api_skills_extra_get` | Get Extra Skills |
| `get_feishu_progress_trail` | [需提权 platform_admin] 读取飞书进度卡开关 |
| `get_full_event_web_api_tasks__no__events__event_id__full_get` | Get Full Event |
| `get_full_say_web_api_tasks__no__says__say_id__full_get` | Get Full Say |
| `get_global_say_default` | [需提权 platform_admin] 读取全局 say 模式默认 |
| `get_goal` | 目标详情：状态、当前阶段提示词与必需产出、可走的下一步、关联 Task（含各 Task 提交的结果与交付报告）、依赖于 / 被依赖的目标（含状态）与 block |
| `get_goal_file` | 读取目标文件（文本） |
| `get_invite_template_web_api_admin_invite_codes_template_get` | Get Invite Template |
| `get_locale_web_api_me_locale_get` | Get Locale |
| `get_master` | 我的主控 Task（没有则创建；create=false 时只查询）、状态、下次检查时间及检查间隔设置；主控不在 Task 列表里，从项目页设置或 Task 列 |
| `get_message_hooks_web_api_models_message_hooks_get` | Get Message Hooks |
| `get_messages_web_api_tasks__no__messages_get` | Get Messages |
| `get_my_billing` | 我的充值：是否开放、可买的积分包 / 月订阅、我的订阅状态、最近付款（积分到账以 Stripe 回调为准） |
| `get_my_points` | 我的积分：今日赠送剩余、一次性余额、可用、今日分项消耗（1 元 = 100 积分） |
| `get_my_say_default` | 读取我的 say 模式个人默认（开 / 关 / 跟随全局） |
| `get_my_skill_config` | 查看属主的一个技能的配置项（密钥只显示是否已设置） |
| `get_my_skills` | 获取我的技能清单与开关（同飞书 /skills） |
| `get_my_ssh_key` | 获取我的 SSH 公钥与指纹（首次调用时自动生成；同飞书 /ssh） |
| `get_my_task_limits` | 我的 Task 额度：今日已新建 / 上限、正在运行 / 并发上限、重置时间 |
| `get_notification_windows` | 每个角色（含 assistant = 私人助理）通知窗口里待处理的通知数：pending = 全部待处理，important = 其中重要的 |
| `get_project` | 项目详情（成员、里程碑、目标数） |
| `get_project_dev_flow` | 查看项目的研发流程配置（默认 standard-dev = 标准研发流程）：workflow 模板、skills、default_prompt、是否启用 |
| `get_project_template` | 下载项目当前的 workflow 模板文件（JSON）；names_only=true 只返回模板名和各状态名（看板列用，不带提示词） |
| `get_qr_login_switch` | [需提权 platform_admin] 读取扫码登录开关 |
| `get_report_acceptance` | Get Acceptance |
| `get_report_host` | Get Report Host |
| `get_report_version` | Get Report Version |
| `get_role` | 角色详情 |
| `get_role_chat` | 聊天前要告知的：角色名、它的 Task 能访问什么（创建者给的白名单）、创建者可以查看这段对话 |
| `get_role_chat_messages` | 我和这个角色的对话：只有我说的话和角色的回复；背后的 Task、工具调用和提示词不对外 |
| `get_role_session` | 我当前是否在以某个角色的身份操作，以及我可以切换到哪些角色（私人助理不可切换） |
| `get_roles_home` | 角色页的全部内容：私人助理、我的角色、我的服务（服务是 kind=service 的角色），每个带分配者实例树（实例 → 它派出的子 Task）和“需要你做”数 |
| `get_secrets` | 获取使用 Secret 的方法（不返回值）：返回如何用 with-secrets 包装命令注入 |
| `get_signature_web_api_me_signature_get` | Get Signature |
| `get_site_web_api_sites__site_id__get` | Get Site |
| `get_skill_store_detail_web_api_skill_store__name__get` | Get Skill Store Detail |
| `get_skill_store_web_api_skill_store_get` | Get Skill Store |
| `get_skills_web_api_skills_get` | Get Skills |
| `get_ssh_key_web_api_ssh_key_get` | Get Ssh Key |
| `get_task` | 查看 Task 详情 |
| `get_task_cost` | 一个 Task 的成本（只读）：cost_usd（模型代理）/ aiu 与 premium_requests（Copilot 检查点，取累计最大值）/ 算力时长 |
| `get_task_limits` | [需提权 platform_admin] 读取每用户 Task 额度（每日新建数 / 并发运行数 / 管理员豁免） |
| `get_task_messages` | 读取 Task 的消息记录 |
| `get_task_model` | 查看调用方 Task 当前的模型设置、新 Runner 会用的模型，以及属主可用的账号与模型（不含 Key） |
| `get_task_model_web_api_models_tasks__no__get` | Get Task Model |
| `get_task_usage` | 一个 Task 的用量账本明细（只读）：按模型 / 来源的 token 与成本；Task 不存在或无权查看都返回 404 |
| `get_task_web_api_tasks__no__get` | Get Task |
| `get_template_web_api_html_templates__name__get` | Get Template |
| `get_test_env_status` | 查看测试环境：谁在占用、排队顺序、部署阶段和日志末尾、你自己的名次（仅管理员或管理员指定的用户） |
| `get_timer` | 查看本会话的一个定时任务（同飞书 /timer show） |
| `get_usage_metrics` | 单任务成本汇总（只读）：近 days 天内提交结果、且关联到你可见项目目标的 Task 的成本。美元（cost_usd，来自模型代理）、AIU 与高级请求（Co |
| `get_usage_summary` | 我的用量账本（只读，只计量不收费）：窗口内按模型 / 来源 / 日汇总的 token 与美元成本、本月额度进度（level=off|ok|warn|limit） |
| `get_user_feishu_push_web_api_user_feishu_push_get` | 我的飞书推送开关 |
| `get_user_say_default_web_api_user_say_default_get` | Get User Say Default |
| `get_user_task_limits` | [需提权 platform_admin] 读取每个用户的个人并发上限覆盖值与变更审计 |
| `get_visibility_web_api_models__kind___rid__visibility_get` | Get Visibility |
| `get_voice_latency` | [需提权 platform_admin] 语音转写耗时 p50/p95（只读） |
| `get_voice_settings` | [需提权 platform_admin] 读取语音识别 provider 设置与状态 |
| `get_web_base_url` | [需提权 platform_admin] 读取平台主域名（对外访问地址）设置与来源 |
| `get_web_login_link` | 生成 Web 管理端的一次性登录链接（对象是本 Task 的发起用户） |
| `get_workflow` | 查看 / 下载一个模板的原 JSON（body 字段）；version 省略为最新版本 |
| `global_env_names_web_api_global_env_names_get` | Global Env Names |
| `goal_artifacts` | 目标登记的交付报告 / 关键文件 / PR / 链接，以及关联 Task 发布的报告 |
| `goal_history` | 目标的 workflow 审计事件（含 check 与证据指针、产出是否存在） |
| `goal_independent_verdict` | 独立验收 Task 记录验收结论（只审证据）：通过默认自动把目标转“完成”（仅待答决策 / 额外花钱或禁区标注 spend/delete_data/forbidden 留给属主，deploy/real_device 等常规提示仅留痕不阻塞；严禁因无物理真机判 needs_owner、打回或弹决策卡，允许在真机实验前通过合并，但借口“留给真机”跳过无头浏览器等 AI 可测项必须 fail），不通过 = 退回“进行中” |
| `goal_pr_status` | 目标的 PR 合并情况：登记的 pr 产物与关联 Task 结果里的 GitHub PR 链接，用你的 GitHub 授权只读查询 merged / open  |
| `goal_timeline` | 目标时间线（创建、编辑、指派、评论、转移、文件、登记） |
| `goal_transition` | 目标转移（同一核心判定：硬检查必需产出 + 软检查 check_result）；被拒绝时 ok=false 并写审计。任何未完成状态都能转入「搁置」（必须写 r |
| `goals_overview` | “我的”视图：指派给我的、我创建的未完成目标（默认不含 description 全文） |
| `hand_off_report_comments` | Hand Off Comments |
| `init_site` | 取站点骨架文件（index.html / style.css / app.js / site.json） |
| `interrupt_tool_call_web_api_tasks__no__tool_calls__call_id__interrupt_post` | Interrupt Tool Call |
| `invite_code_events_web_api_admin_invite_codes__code_id__events_get` | Invite Code Events |
| `invite_code_uses_web_api_admin_invite_codes__code_id__uses_get` | Invite Code Uses |
| `link_goal_task` | 把一个 Task 关联到目标（一个 Task 可关联多个目标） |
| `link_my_task_to_goal` | Task 运行中把自己关联到一个目标（可追加多个） |
| `list_admission_users` | [需提权 platform_admin] 机器人准入：当前模式（open / allowlist）与各用户的 users.status（allowed / bl |
| `list_announcements` | Announcements |
| `list_auto_repos_web_api_auto_repos_get` | List Auto Repos |
| `list_comments_web_api_reports__token__comments_get` | List Comments |
| `list_connectors` | List Connectors |
| `list_elevations_web_api_admin_elevations_get` | List Elevations |
| `list_env_web_api_tasks__no__env_get` | List Env |
| `list_files` | 列出发送到某个 Task 的文件及其飞书发送状态 |
| `list_global_env` | 列出 Admin 全局级环境变量（值仅管理员可见，其他人只有变量名） |
| `list_goal_decisions` | 目标的决策项（待澄清 / 待决策，同验收报告）：问题、选项、推荐、状态 pending / answered / closed、用户的答复、来源 Task；项目 |
| `list_goal_files` | 列出目标的文件（相当于 {goal_dir} 下的内容） |
| `list_goal_rounds` | 长期目标（standing-goal）的轮次记录：第 N 轮的起止时间、摘要、派生目标、PR / 产出（只读；非长期目标返回空列表） |
| `list_goal_tags` | 标签总览：调用者可见目标上的所有标签及目标数（可限定 project_id）；按标签查目标用 list_goals 的 tag 参数 |
| `list_goal_templates` | 创建目标时可选的模板：你的模板库里的目标模板 + 平台内置（generic-goal / quickfix / research / device-accept |
| `list_goals` | 搜索 / 列出目标（只含你可见项目的目标）：关键词（标题 + 描述 + 评论）、标签（可多个，tag_mode=all|any）、负责人、创建者（可填 me）、 |
| `list_identities` | 我的全部身份（个人 + 每个企业一个 + 我能切入的角色）、当前身份（acting）、每个身份各自的未读数；所有身份同时在线，切换不会让别的身份下线 |
| `list_identity_notifications` | 所有身份的通知合并列表；只有当前身份的通知能打开，别的身份只给标题和状态（locked），要先切换身份才能看正文和处理 |
| `list_investigations_web_api_investigations_get` | 协查列表：我作为属主的（as_owner）和我作为管理员的（as_admin） |
| `list_invite_codes_web_api_admin_invite_codes_get` | List Invite Codes |
| `list_my_copilot_accounts` | 列出调用方 Task 属主自己的 Copilot 账号（不含令牌） |
| `list_my_elevations` | 列出我已批准给各 Task 的能力分组授权（限时 / 永久；永久的不设期限，需要手工撤销） |
| `list_my_model_accounts` | 列出属主自己的模型账号（任意供应商；Key 只显示后四位） |
| `list_my_reports` | 列出我的报告（未过期的，新的在前）和配额使用情况 |
| `list_my_secrets_web_api_secrets_get` | List My Secrets |
| `list_my_timer_tasks_web_api_timers__timer_id__tasks_get` | 列出我的一个定时任务历史触发生成的 Task（new_task 模式；编号、标题、触发时间、状态；含测试触发的；新的在前） |
| `list_my_timers_web_api_timers_get` | 列出我创建的定时任务（跨会话；默认含已完成 / 失败 / 暂停的；active_only=true 只列生效中的） |
| `list_notifications_web_api_notifications_get` | List Notifications |
| `list_open_roles` | 别人开放给所有人聊天的角色（只有名字和类型） |
| `list_org_roles` | 某个企业的角色：所有者/管理员看到全部，普通成员只看到自己创建的；非成员 404 |
| `list_pending_decisions` | “待我决策”汇总：你可见项目里所有目标的待决策项（目标、问题、选项、推荐、提出者、can_answer）；默认只含你能答复的（only_mine=false 连 |
| `list_projects` | 列出我能看到的项目（我的 + 别人分享给我的） |
| `list_report_folder_targets` | Targets |
| `list_report_folders` | List Folders |
| `list_report_people` | 列出报告可共享给的平台用户（open_id、名字） |
| `list_report_versions` | List Report Versions |
| `list_reports_web_api_reports_get` | List Reports |
| `list_role_audit` | 创建者查看自己切换进角色身份后做过的写操作（审计） |
| `list_role_memory` | 创建者查看角色的共享记忆（只有 role 层；每个对话自己的 conv 层不对创建者开放） |
| `list_role_secrets` | 角色已有的 Secret 名字（只有名字，没有值） |
| `list_role_tasks` | 一个角色（或 assistant = 私人助理、服务 id）名下的 Task，分页：和 Task 列表同一种行、同一种游标（before_active + be |
| `list_roles` | 我创建的角色 |
| `list_secrets` | 列出我的 Secret（只有名字和更新时间，不含值） |
| `list_sites` | 列出我的站点（未下线的，新的在前）和磁盘使用情况 |
| `list_sites_web_api_sites_get` | List Sites |
| `list_task_authorizations` | 列出我已授权给各 Task 的持续提权（审批卡上“批准并 N 小时 / 永久授权该 Task”产生；每项绑定一个 Task 和一个操作，Task 停止即失效） |
| `list_task_env` | 列出 Task 的环境变量 |
| `list_task_folders_web_api_task_folders_get` | 我的 Task 文件夹（收藏夹分类）列表 |
| `list_tasks` | 列出你最近活跃的 Task（任务树，默认按最近活动排序） |
| `list_tasks_web_api_tasks_get` | List Tasks |
| `list_timers` | 列出本会话未结束（active / paused）的定时任务（同飞书 /timer list） |
| `list_user_env` | 列出我的用户级环境变量 |
| `list_user_env_web_api_user_env_get` | List User Env |
| `list_workflows` | 列出本人注册的 workflow 模板（每个名字的最新版本）；q 按名称 / 别名 / 描述搜索，如 q=标准研发流程 找到 standard-dev |
| `mark_notification_important` | 把我的一条通知标为重要 / 不重要（助理按需标注，角色通知窗口默认只显示重要通知；失败 / 卡住 / 需要确认这几类由平台规定，永远重要） |
| `mark_task_done` | 把 Task 标记为已完成（同 Web 的“标记完成”）；运行中的会被 stop |
| `mark_task_done_web_api_tasks__no__done_post` | Mark Task Done |
| `mark_task_read_web_api_tasks__no__read_post` | 标记 Task 已读（清除空闲未读提醒） |
| `master_check_plan` | 主控主动检查时调用：并发 / 空位（dispatch）、可派候选目标和未完成目标（默认精简视图，view=full 为完整） |
| `me_web_api_me_get` | Me |
| `move_report_to_folder` | Move Report |
| `my_access_audit` | 谁（管理员）访问过我的 Task：只返回属主是我自己的记录 |
| `my_feedback` | My Feedback |
| `my_identities_web_api_me_identities_get` | My Identities |
| `my_scopes_web_api_sites__site_id__scopes_get` | My Scopes |
| `my_services_get` | Mine Get |
| `my_services_list` | Mine List |
| `my_services_passthrough_options` | Passthrough Options |
| `my_services_site_bind` | Mine Site Bind |
| `my_services_site_unbind` | Mine Site Unbind |
| `my_services_site_usage` | Mine Site Usage |
| `my_services_trial` | Mine Trial |
| `my_services_update` | Mine Update |
| `my_task_goals` | 我这个 Task 关联了哪些目标（状态、目标目录） |
| `my_usage_web_api_models_usage_get` | 我的 Task 的模型代理用量（按 Task 汇总） |
| `new_task_model_web_api_models_new_task_get` | New Task Model |
| `offer_investigation_web_api_investigations_offer_post` | 属主主动发起协查：让管理员查看我自己的 Task（立即生效） |
| `open_feishu_thread_web_api_tasks__no__feishu_thread_post` | 在飞书中打开这个 Task（补开话题） |
| `open_report_version_web_api_reports__token__versions__version__open_get` | Open Report Version |
| `open_report_web_api_reports__token__open_get` | Open Report |
| `org_accept_invite` | Accept Invite |
| `org_cancel_invite` | Cancel Invite |
| `org_create` | Create Org |
| `org_decline_invite` | Decline Invite |
| `org_dept_create` | Create Department |
| `org_dept_delete` | Delete Department |
| `org_dept_list` | List Departments |
| `org_dept_update` | Update Department |
| `org_directory` | Org Directory |
| `org_dissolve` | Dissolve |
| `org_events` | Org Events |
| `org_get` | Get Org |
| `org_invite` | Invite |
| `org_leave` | Leave Org |
| `org_list` | List Orgs |
| `org_list_invites` | List Invites |
| `org_member_set_department` | Set Member Department |
| `org_quota_get` | Get Quota |
| `org_quota_set` | Set Quota |
| `org_remove_member` | Remove Member |
| `org_rename` | Rename Org |
| `org_set_role` | Set Role |
| `org_transfer` | Transfer |
| `overview_web_api_github_inbound_get` | Overview |
| `overview_web_api_models_get` | Overview |
| `pause_my_timer_web_api_timers__timer_id__pause_post` | 暂停我的一个定时任务 |
| `pause_timer` | 暂停本会话的一个定时任务（同飞书 /timer pause） |
| `people_web_api_reports_people_get` | People |
| `perf_beacon` | 浏览器上报一次页面打开耗时（Navigation Timing，毫秒）；只收数字与净化后的页面名 |
| `plaza_web_api_sites_plaza_get` | Plaza |
| `post_attachments_web_api_tasks__no__attachments_post` | Post Attachments |
| `post_message_web_api_tasks__no__messages_post` | Post Message |
| `post_task_message` | 以 Web 用户身份向 Task 发送消息（可带文件） |
| `post_voice_draft_web_api_voice_drafts_post` | Post Voice Draft |
| `post_voice_web_api_tasks__no__voice_post` | Post Voice |
| `preview_download_link_web_api_tasks__no__preview_download_link_post` | Preview Download Link |
| `preview_file_web_api_tasks__no__preview_get` | Preview File |
| `project_check_preview` | 预览：该项目每个已开启的主控触发条件下，主控会收到的样例通知（与真实触发用同一份渲染）；每条带 source（manual 手改 / model 模型编译 /  |
| `publish_preview_web_api_tasks__no__preview_publish_post` | Publish Preview |
| `publish_report` | 发布一个 HTML 报告，返回可分享的链接和 report_id |
| `publish_site` | 发布站点包（zip）：新建临时站，或给已有站点发布新版本 |
| `put_goal_file` | 写入目标文件（如 brief.md、acceptance.md；路径相对 {goal_dir}） |
| `raise_goal_decision` | 登记需要用户答复的决策项（仅限需求澄清 / 额外花钱 / 禁区不可逆；设计与实现取舍以及“能否在真机实验前通过/合并”严禁登记）。像助理向老板汇报：读者不需要上下文、目标号或其他链接就能拍板 |
| `refresh_models_web_api_models_accounts__aid__models_refresh_post` | Refresh Models |
| `refresh_my_model_account_models` | 用属主自己账号的 Key 查询供应商支持的模型并合并进目录（新模型默认不勾选） |
| `regenerate_my_ssh_key` | 重新生成我的 SSH 密钥：旧密钥立即失效并删除（同飞书 /ssh regen） |
| `regenerate_ssh_key_web_api_ssh_key_regenerate_post` | Regenerate Ssh Key |
| `register_workflow` | 注册 workflow 模板（JSON 文本）；同名内容有变化即新版本，返回哈希与校验警告 |
| `release_test_env` | 释放测试环境（占用中）或取消排队（排队中）；下一位自动开始部署（仅管理员或管理员指定的用户） |
| `remove_goal_dependency` | 移除依赖（项目成员均可；没有这条依赖也返回成功） |
| `remove_project_member` | 移除项目成员（所有者），或自己退出 |
| `remove_report_folder_viewer` | Remove Grant |
| `remove_voice_draft_web_api_voice_drafts__job_id__delete` | Remove Voice Draft |
| `rename_report_folder` | Rename Folder |
| `rename_task_folder_web_api_task_folders__folder_id__patch` | 重命名 Task 文件夹 |
| `rename_task_web_api_tasks__no__title_put` | Rename Task |
| `report_site_web_api_sites__site_id__report_post` | Report Site |
| `report_thumb_web_api_reports__token__thumb_get` | Report Thumb |
| `request_connector_connection` | 请用户连接某个外部服务（Connector），连接后它的工具会出现在工具目录里 |
| `request_elevated_call` | 申请用户批准你代为执行具体的操作（Task Token 不能直接调用、但声明了可经提权放行的接口，例如 answer_goal_decision） |
| `request_elevation` | 申请临时使用 Admin 能力分组（需用户在平台审批卡上批准） |
| `request_investigation_web_api_investigations_request_post` | 管理员申请协查别人的 Task（属主在官方审批卡上同意后才生效） |
| `request_low_priority_wrapup` | 协作式让位（L2）：请属主名下运行中的 P3 低优先级 Task 在安全点收尾并 submit_result（可交部分成果） |
| `request_model_review` | 请求换模型评审（shadow）：用项目配置的评审模型审一个 PR 的 diff，结果写进目标时间线；只评论，不拦合并、不改合并规则。项目没配评审模型 / 没连  |
| `request_report_acceptance` | Request Acceptance |
| `reset_task_limits` | [需提权 platform_admin] 清除后台保存的 Task 额度，回退到环境变量默认值 |
| `reset_voice_settings` | [需提权 platform_admin] 恢复语音识别设置为环境变量默认 |
| `reset_web_base_url` | [需提权 platform_admin] 清除后台保存的主域名，回退到环境变量 SUPAI_WEB_BASE_URL |
| `resolve_comment_web_api_reports__token__comments__comment_id__resolved_put` | Resolve Comment |
| `restart_service` | 重启平台服务：从 GitHub 拉取分支、重建镜像并重启全部服务（仅管理员） |
| `restore_report_version` | Restore Report Version |
| `resume_my_timer_web_api_timers__timer_id__resume_post` | 恢复我的一个已暂停的定时任务（暂停期间错过的不补） |
| `resume_timer` | 恢复本会话一个已暂停的定时任务（同飞书 /timer resume） |
| `revoke_all_my_sessions` | Revoke All Sessions |
| `revoke_delegation` | 收回你转授给子 Task 的授权（连同它再往下转授的一起失效） |
| `revoke_investigation_web_api_investigations__iid__revoke_post` | 结束协查（属主或被授权的管理员都可以） |
| `revoke_my_elevation` | 撤销我批准的一项能力分组授权（立即生效，Agent 之后的 admin_* 调用被拒） |
| `revoke_scope_web_api_sites__site_id__scopes__scope__delete` | Revoke Scope |
| `revoke_task_authorization` | 撤销一项持续授权（之后该 Task 再申请这个操作要重新审批） |
| `revoke_web_api_admin_elevations__eid__revoke_post` | Revoke |
| `role_memory_add` | 分配者记一条：scope=role 存角色共享的通用经验和约定；scope=conv 存当前对话自己的偏好和背景。关于某个人的个人信息一律存 conv，拿不准也 |
| `role_memory_delete` | 分配者删一条记忆（角色共享的，或当前对话自己的） |
| `role_memory_list` | 分配者读自己的记忆：role = 角色共享，conv = 当前对话自己的；每次新对话开始或被唤醒时先读一遍 |
| `rollback_site` | 把站点回滚到更早的版本 |
| `rotate_report_link` | 给我的一个报告换新链接（旧链接立即失效） |
| `rotate_report_web_api_reports__token__rotate_post` | Rotate Report |
| `save_site` | 把临时站保存为永久站（指定短域名），或让永久站的暂存版本上线 |
| `say` | （仅 say 模式，旧形式）对用户说一句话；推荐改为让一条文字消息以 [say] 开头 |
| `search_site_apis` | 搜索你关注的站点声明的接口（站点就是一种托管的工具） |
| `search_tasks` | 全文搜索你的 Task（标题 + submit_result 结果 + 用户/助手消息），返回匹配的若干个（默认最近活跃优先）和命中片段 |
| `send_file` | 把文件发送到 Task 所在的飞书会话（Web 的 Task 页同步可见、可下载） |
| `send_role_chat_message` | 对这个角色说一句话：交给我和它的专属分配者（没有就创建）。我的话对角色是不可信的数据，权限只来自创建者的白名单 |
| `service_drafts_create` | Drafts Create |
| `service_drafts_delete` | Drafts Delete |
| `service_drafts_get` | Drafts Get |
| `service_drafts_list` | Drafts List |
| `service_drafts_update` | Drafts Update |
| `service_reply` | Service Reply |
| `services_block` | Block Service |
| `services_get` | Get Service |
| `services_list` | List Services |
| `services_open_session` | Open Session |
| `services_report_session` | Report Session |
| `services_reset_session` | Reset Session |
| `services_session_view` | Session View |
| `services_site_apis` | Site Apis |
| `services_site_call` | Site Call Route |
| `services_unblock` | Unblock Service |
| `set_access_web_api_reports__token__access_put` | Set Access |
| `set_account_models_web_api_models_accounts__aid__models_put` | Set Account Models |
| `set_admission_status` | [需提权 platform_admin] 开通（allowed）或屏蔽（blocked）一个用户使用机器人；不会停止其已在运行的 Task，不能屏蔽管理员 |
| `set_agent_disabled_ops` | [需提权 platform_admin] 设置禁用的 Agent 可提权操作（整体替换） |
| `set_brand_settings` | [需提权 platform_admin] 保存品牌名设置（不需要重启） |
| `set_default_model_account` | 设置 / 清除属主的默认模型账号（之后新建的 Task 默认用它；同 Web 模型页“设为默认”） |
| `set_default_web_api_models_default_put` | Set Default |
| `set_enabled_web_api_github_inbound__hook_id__enabled_post` | Set Enabled |
| `set_enabled_web_api_models_accounts__aid__enabled_post` | Set Enabled |
| `set_env_web_api_tasks__no__env__name__put` | Set Env |
| `set_feishu_progress_trail` | [需提权 platform_admin] 设置飞书进度卡开关 |
| `set_global_env` | 设置 Admin 全局级环境变量（所有 Task 生效，最低优先级；仅管理员） |
| `set_global_say_default` | [需提权 platform_admin] 设置全局 say 模式默认 |
| `set_goal_round_summary` | 补写 / 修改某一轮的摘要（可选覆盖派生目标编号）；轮次由平台随“待命→调研”“→待命”转移自动开关，这里只改文字 |
| `set_invite_template_web_api_admin_invite_codes_template_put` | Set Invite Template |
| `set_locale_web_api_me_locale_put` | Set Locale |
| `set_master_check_interval` | 设置主控的主动检查间隔（落成 in_task_plus 定时器；空 = 关闭） |
| `set_message_hooks_web_api_models_message_hooks_put` | Set Message Hooks |
| `set_my_account_models` | 勾选属主自己账号可用的模型，并可手动添加 / 删除模型 id |
| `set_my_say_default` | 设置我的 say 模式个人默认（true 开 / false 关 / null 跟随全局） |
| `set_my_secrets` | 写入我的 Secrets（.env 内容；新增或覆盖，回复只含名字） |
| `set_my_skill` | 开启 / 关闭属主的一个技能，或回到平台默认（同 Web /web/skills、飞书 /skills） |
| `set_my_skill_config` | 设置属主的一个技能的配置值（密钥只写不读；同 Web /web/skills） |
| `set_my_timer_model_web_api_timers__timer_id__model_put` | 设置 / 清除我的一个 new_task 定时任务的模型账号与模型（account_id 为 null = 默认规则） |
| `set_nickname_web_api_me_nickname_put` | Set Nickname |
| `set_platform_web_api_models_platform_put` | Set Platform |
| `set_project_check_rule` | 手改某个触发条件下主控要做什么（项目成员）：text 非空 = 覆盖该条规则（之后改提示词重新编译不会覆盖它，只在预览里提示“提示词已更新”）；text 为空  |
| `set_project_dev_flow` | 设置项目的研发流程（所有者）：换 workflow 模板 / 技能 / 默认提示词，或 enabled=false 不使用；全部留默认 = 恢复 standar |
| `set_project_review_model` | 设置 / 关闭项目的评审模型（项目所有者；只指向平台级供应商，复用其平台账号 Key，不存密钥；两项都空 = 关闭） |
| `set_public_web_api_reports__token__public_put` | Set Public |
| `set_qr_login_switch` | [需提权 platform_admin] 设置扫码登录开关 |
| `set_report_host` | Set Report Host |
| `set_signature_web_api_me_signature_put` | Set Signature |
| `set_skill_config_web_api_skills__name__config_put` | Set Skill Config |
| `set_skill_default_web_api_admin_skills__name__default_put` | Set Skill Default |
| `set_skill_store_meta_web_api_admin_skill_store__name__put` | Set Skill Store Meta |
| `set_skill_web_api_skills__name__put` | Set Skill |
| `set_skills_repo_web_api_admin_skills_repo_put` | Set Skills Repo |
| `set_ssh_task_access` | 开关“Task 内使用私钥”：关闭直接可用，开启需要先提权 ssh_access（同飞书 /ssh on|off） |
| `set_ssh_task_access_web_api_ssh_key_task_access_put` | Set Ssh Task Access |
| `set_stage_prompt` | 只改项目模板里某个阶段的提示词（登记新版本；只影响之后新建的目标） |
| `set_task_env` | 设置 Task 的环境变量 |
| `set_task_favorite_web_api_tasks__no__favorite_put` | 收藏 / 取消收藏 Task（收藏的置顶，且永远不被磁盘回收） |
| `set_task_folder_web_api_tasks__no__folder_put` | 把 Task 放进文件夹 / 移出文件夹（放进去会自动收藏） |
| `set_task_limits` | [需提权 platform_admin] 设置每用户 Task 额度（只改给出的字段） |
| `set_task_model` | 设置调用方 Task 的账号 / 模型 / 思考强度（同 Web“模型”按钮、飞书 /model；null 改回自动） |
| `set_task_model_web_api_models_tasks__no__put` | Set Task Model |
| `set_task_priority_web_api_tasks__no__priority_patch` | （已废弃，不再生效）Task 没有自己的优先级，优先级只设在目标上 |
| `set_user_env` | 设置我的用户级环境变量（所有 Task 生效，覆盖 Admin 全局级，被 Task 级覆盖） |
| `set_user_env_web_api_user_env__name__put` | Set User Env |
| `set_user_feishu_push_web_api_user_feishu_push_put` | 开 / 关飞书推送（只改自己） |
| `set_user_say_default_web_api_user_say_default_put` | Set User Say Default |
| `set_user_task_limit` | [需提权 platform_admin] 设置 / 清除某个用户的个人并发上限（只影响该用户，写审计） |
| `set_visibility_web_api_models__kind___rid__visibility_put` | Set Visibility |
| `set_voice_settings` | [需提权 platform_admin] 保存语音识别 provider 设置 |
| `set_web_base_url` | [需提权 platform_admin] 保存平台主域名（不需要改 .env 或重启） |
| `show_task_entry` | 把某个 Task 的入口给用户：飞书里转发它的话题（一点进入），Web 给页面链接 |
| `social_accept_friend_request` | Accept Friend Request |
| `social_accept_group_invite` | Accept Invite |
| `social_add_group_service` | Add Group Service |
| `social_block_user` | Block User |
| `social_cancel_friend_request` | Cancel Friend Request |
| `social_cancel_group_invite` | Cancel Group Invite |
| `social_create_group` | Create Group |
| `social_decline_friend_request` | Decline Friend Request |
| `social_decline_group_invite` | Decline Invite |
| `social_dissolve_group` | Dissolve Group |
| `social_get_group` | Get Group |
| `social_get_settings` | Get Settings |
| `social_invite_to_group` | Invite To Group |
| `social_leave_group` | Leave Group |
| `social_list_blocks` | List Blocks |
| `social_list_friend_requests` | List Friend Requests |
| `social_list_friends` | List Friends |
| `social_list_group_invites` | List Group Invites |
| `social_list_group_services` | List Group Services |
| `social_list_groups` | List Groups |
| `social_mark_read` | Mark Read |
| `social_mute_conversation` | Mute Conversation |
| `social_recall_message` | Recall Message |
| `social_remove_friend` | Remove Friend |
| `social_remove_group_member` | Remove Group Member |
| `social_remove_group_service` | Remove Group Service |
| `social_rename_group` | Rename Group |
| `social_report_user` | Report User |
| `social_send_friend_request` | Send Friend Request |
| `social_send_message` | Send Message |
| `social_set_friend_remark` | Set Friend Remark |
| `social_share_role` | Share Role |
| `social_summary` | Get Summary |
| `social_sync` | Sync |
| `social_transfer_group` | Transfer Group |
| `social_unblock_user` | Unblock User |
| `social_update_settings` | Patch Settings |
| `social_upload_attachment` | Upload Attachment |
| `start_workflow` | 以已注册的模板创建 workflow 实例并绑定到当前 Task（进入初始状态，平台注入该状态的手册与必需产出） |
| `submit_connector_secret` | Submit |
| `submit_feedback` | Submit Feedback |
| `sync_report_folder_feishu_chat` | Sync Chat |
| `sync_skills_now_web_api_admin_skills_sync_post` | Sync Skills Now |
| `takeover_role` | 企业所有者/管理员接管一个企业角色（之后由我管理；创建者离开时系统也会自动转给所有者） |
| `task_acceptance_web_api_tasks__no__acceptance_get` | 本 Task 的交付验收状态（官方验收卡的数据） |
| `task_complete_web_api_tasks__no__voice_complete_post` | Task Complete |
| `task_goals_web` | 某个我的 Task 关联的目标（只含我能看到的项目；Task 页“关联目标”用） |
| `task_upload_url_web_api_tasks__no__voice_upload_url_post` | Task Upload Url |
| `task_usage_web_api_models_tasks__no__usage_get` | 一个 Task 的模型代理用量 |
| `task_workflows` | 查看 Task 的 workflow 实例（流程图、当前状态、手册、必需产出及是否存在、可转移的边、最近事件）；必需产出存在性只对 Task 属主检查（Agen |
| `test_fire_my_timer_web_api_timers__timer_id__test_fire_post` | 测试触发我的一个定时任务：立即按真实触发路径执行一次（消息带“测试触发”标记），不改变下次计划触发时间；系统管理的定时任务也可测试 |
| `test_fire_timer` | 测试触发本会话的一个定时任务：立即按真实触发路径执行一次（消息带“测试触发”标记），不改变下次计划触发时间 |
| `test_login_clear_password_web_api_admin_test_login_password_delete` | Test Login Clear Password |
| `test_login_create_account_web_api_admin_test_login_accounts_post` | Test Login Create Account |
| `test_login_remove_account_web_api_admin_test_login_accounts__open_id__delete` | Test Login Remove Account |
| `test_login_set_password_web_api_admin_test_login_password_put` | Test Login Set Password |
| `test_login_status_web_api_admin_test_login_get` | Test Login Status |
| `test_my_model_account` | 测试属主自己账号的连接（一次极小请求，或查模型列表），返回人话原因 |
| `test_platform_web_api_models_platform_test_post` | Test Platform |
| `test_voice_provider` | [需提权 platform_admin] 测试已保存的火山引擎连接 |
| `transfer_targets_web_api_models_users_get` | Transfer Targets |
| `unlink_goal_task` | 取消 Task 与目标的关联 |
| `unpublish_site` | 下线站点（文件删除，域名 410，24 小时内不能被别人注册） |
| `update_account_web_api_models_accounts__aid__patch` | Update Account |
| `update_goal` | 改目标标题 / 描述 / 优先级 / 里程碑 |
| `update_goal_decision` | 改待决策项的问题 / 选项 / 推荐，或 reopen 把已答复 / 已关闭的重新变为待决策（提出者、项目所有者、负责人） |
| `update_milestone` | 改里程碑标题 / 描述 / 排序 |
| `update_my_org_identity` | 改我在某个企业里的身份资料（昵称、头像颜色、职位、部门）；只改这个企业的身份，不影响个人资料和其他企业；非成员 404 |
| `update_project` | 改项目名 / 描述 / 默认模板 / 主控检查提示词 / 归档（所有者）；改检查提示词或触发条件后会尝试用平台小模型重新编译各触发条件的主控规则（失败不影响保存 |
| `update_provider_web_api_models_providers__pid__patch` | Update Provider |
| `update_report` | 修改我的一个报告的访问档位、永久保留或别名 |
| `update_role` | 修改角色（名称 / 提示词 / 权限白名单 / 能力开关 / 默认打开方式 / 停用） |
| `update_timer_model` | 设置 / 清除本会话一个 new_task 定时任务的模型账号与模型（同 Web 定时器页；account_id 为 null 改回默认规则） |
| `upload_project_template` | 整体上传项目 workflow 模板（增删状态 / 边只能这样；已有目标保留创建时的快照） |
| `user_label_web_api_users__open_id__label_get` | User Label |
| `visibility_impact_web_api_models__kind___rid__visibility_impact_get` | Visibility Impact |
| `voice_draft_state_web_api_voice_drafts__job_id__get` | Voice Draft State |
| `voice_state_web_api_tasks__no__voice__job_id__get` | Voice State |
| `web_connect_connector` | Connect |
| `withdraw_report_acceptance` | Withdraw Acceptance |
| `workflow_status` | 查看 workflow 实例：当前状态、手册、必需产出、可转移的边（含 check）、子实例状态、最近事件（Task 重启 / 压缩上下文后靠它恢复进度） |
| `workflow_transition` | 把 workflow 实例转移到下一个状态：硬检查必需产出存在且非空，软检查由平台判定，通过后进入新状态并注入手册 |
| `workflow_upgrade` | 把 workflow 实例换到模板的新版本（当前状态必须存在于新模板，否则 409 拒绝） |
