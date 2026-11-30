# 环境信息地图：宿主机 / 集群 / 云 / 设备 在哪、怎么访问

**给 Agent 的总原则（用户 2026-11-30 明确）**

1. 火山云、宿主机、部署、环境配置类的事，**不要找用户**。先查本文、环境变量（只看变量名）、设备能力、平台操作，**穷尽后**才问。
2. 真找不到才问，**只问一次**，把所有缺的东西合成一份清单一次问完（不要一项一项、分多轮要用户点）。需要用户点的东西（设备租约、提权审批、放行域名）也合并：一次申请、一次批准。
3. 用户答复后**立刻**把答案连同来源与日期写进本文的“用户已答复的事实”一节（走 PR），不要只记个人 memory。将来同样的问题不许再问。
4. 能用设备能力 / 平台操作自己完成的（改宿主机 `.env`、生成密钥取公钥、调云 API），自己做完，不转给用户。
5. 不绕过隔离：出口隔离（#272）、租约、审批都是正门，别找旁路。重启 / 部署仍须用户明确说“部署”。

## 1. 访问路径总表

| 目标 | 路径 | 能不能用 / 需要什么 |
|---|---|---|
| 宿主机 shell | `ssh root@14.103.36.220`（宿主机**公网 IP**，密钥 `/run/secrets/ssh_key`，ssh 配置已自动走 egress 代理 CONNECT，实测 2026-11-30 **可用**，无需租约） | ✅ 首选路径。注意：`ssh root@172.31.0.1`（内网网关）**不能**用：#272 后 Runner 到网关只放行 api:8080 / 代理 :3128 / DNS，SSH 被代理/防火墙拒（实测 `Proxy error 403`）。不要再试，不是密钥问题 |
| 宿主机 shell | 平台设备能力：`list_devices_web_api_devices_get` → `request_device_lease(capabilities=["cli"])` → `device_exec` | 设备是用户自己的机器（目前“我的电脑”= 用户的 Mac，`cli` + `gui.browser`），**不是宿主机本身**；要宿主机 shell，须从该设备再 ssh 到宿主机（宿主机公网地址见下“用户已答复的事实”）。租约要用户在审批卡点一次批准（建议选“仅本 Task”/限时）；批准前 `device_exec` 返回 403 NoLease |
| 部署状态 | `get_deploy_status`（只读） | 属主是管理员即可，实测可用，无需审批 |
| 重启/部署 | `restart_service`（要 ack 固定文本） | 仅管理员；**必须用户明确说“部署”**，且是极严重操作，不走提权 |
| 部署日志 | Web `/web/api/admin/deploy/{id}/logs` | 故意不做成 Agent 操作（避免日志进对话） |
| 环境变量（平台层） | `list_global_env` / `list_user_env`（以及对应的 set/delete 操作，用 `supai_tool_search "env"` 找） | 三级：Admin 全局 < 用户 < Task。管理员能看到全局值（**别打印**）。这些只影响 Runner 的环境，**不影响宿主机 `deploy/.env`、egress 容器** |
| 宿主机配置 | 真实 `.env` 在宿主机 **`/root/agent-platform/deploy/.env`**（`/opt/supai/deploy` 是 deploy 容器内路径，宿主机上只有 litellm 目录；2026-11-30 实测） | 只能经宿主机 shell 改（设备能力里 ssh），没有平台 API。用户 2026-11-23 授权：可改配置，**不重启**；重建 egress 容器属于“重启”，列入需确认 |
| 数据目录 | `/data`（用户所有 Task 共享，永久）：`memory/`、`secrets/`、`k8s-supai/`、`shared/` | 直接读写；不要 cat 密钥文件 |
| 其他 Task 的 workspace | `/task/<编号>/`（只读，`create_task(mount_task_dir=…)`） | 需创建时挂载 |
| K8s 测试集群 | `export KUBECONFIG=/data/k8s-supai/admin-kc.yaml; /data/k8s-supai/bin/kubectl …`；平台用 `supai-controller.kubeconfig`（仅 `supai-runners` 命名空间） | 可用（VKE cn-shanghai，Task 858 建）。说明见 `/data/k8s-supai/README.txt`（不要 cat kubeconfig） |
| 火山云 API | 变量 `HUOSHAN_ID` / `HUOSHAN_KEY`（AK/SK），脚本 `deploy/k8s/vke/volc.py` | 凭据在 Task 环境里可用；但 Runner 出口被代理限制，**`open.volcengineapi.com:443` 要在 egress 放行/可达**（见 2）。实测从 Runner 直连/经代理都不通 |
| 公网出口 | `HTTPS_PROXY=http://172.31.0.1:3128`（egress 代理） | 只放行公网地址；私网 / 回环 / 元数据 / 网关 / Runner 网段一律 403 |
| 其他凭据变量 | 见第 3 节 | 只记名字，不打印值 |

## 2. 出口 403 与放行

`403 Forbidden`（CONNECT）= egress 的目的地策略拒绝：目标解析到私网/回环/链路本地/元数据/网关。**不是 Agent 权限问题**。放行：宿主机 `deploy/.env` 里设置

```
SUPAI_EGRESS_ALLOW=<逗号或空白分隔：CIDR / IP / 域名 / *.域名，可带 :端口>
```

然后重建 egress 容器让它生效（`docker compose up -d egress`，不影响 Runner）。写法见 `supai/egress/policy.py` 顶部。实测（2026-11-30）：`CONNECT open.volcengineapi.com:443` 返回 403，是 egress 目的地策略拒绝（多半因为宿主机在火山云内、该域名解析到 100.x 内网段）。解法就是把 `open.volcengineapi.com:443` 写进宿主机 `SUPAI_EGRESS_ALLOW` 并重建 egress（需宿主机 shell，见第 1 节设备路径）。`api.cloudflare.com` 可达（实测 HTTP 401，说明路径通但环境里的 `CLOUDFLARE_API_TOKEN` 被拒，用前先 `/user/tokens/verify`）。

## 3. 凭据变量（只列名与用途，值永不打印）

| 变量 | 用途 |
|---|---|
| `SUPAI_TASK_TOKEN` | 调平台 API 的 Task 令牌；**绝不能打印**（不要 `env \| grep SUPAI` 后贴出） |
| `SUPAI_API_URL` | 平台 API 地址（`http://api:8080`） |
| `SUPAI_SSH_KEY_FILE` | 指向 `/run/secrets/ssh_key`；历史上用于宿主机 SSH，#272 后不通 |
| `SUPAI_COPILOT_TOKEN_FILE` | 宿主机 Copilot 令牌，**不要用来操作 GitHub** |
| `SUPAI_SKILL_CONFIG_FILE` / `SUPAI_SKILL_MCP_FILE` | 技能配置 / MCP 配置（含技能密钥） |
| `HUOSHAN_ID` / `HUOSHAN_KEY` | 火山云 AK / SK |
| `DEEPSEEK_API_KEY` | DeepSeek 模型 |
| `TAVILY_API_KEY` | Tavily 搜索 |
| `CLOUDFLARE_API_TOKEN` / `CLOUDFLARE_ACCOUNT_ID` | Cloudflare |
| `ANDROID_RELEASE_KEYSTORE_*` | Android 发布签名 |
| `HTTPS_PROXY` / `NO_PROXY` | egress 代理 / 直连名单（`api,litellm`） |
| GitHub | 不在环境变量里：`git` 凭证助手自动提供属主 token |

查看有哪些变量：`env | cut -d= -f1`（只取名字）。

## 4. 常见报错 → 合法解法

| 现象 | 原因 | 解法 |
|---|---|---|
| `ssh root@172.31.0.1` → `Proxy error 403` | 出口隔离 #272 | 不用 Task 直连；走设备能力 |
| `device_exec` → 403 `NoLease` / `LeaseExpired` | 没有或已过期的设备租约 | `request_device_lease` 一次，等批准通知 |
| 403 `UntrustedContext` | 本轮输入不是属主本人 | 等属主本人发消息再做 |
| 403 `NotElevated` | 该操作需先经审批 | `request_elevated_call`（一批一张卡）或 `request_elevation`，批准后用**完全相同**参数调用一次 |
| 403（管理员接口） | 属主不是 `platform_admin` | 需要属主批准提权，或让管理员做；一次性把所有需提权的操作合并成一份清单 |
| CONNECT 到某域名 403 | egress 目的地策略 | 见第 2 节 |
| `restart_service` 不可调 | 需用户明确说“部署” | 不要自行触发 |

## 5. 用户已答复的事实（问过一次就记在这里；格式：日期｜来源｜内容）

- 2026-11-23｜用户：宿主机可 `ssh root@172.31.0.1`（现已被 #272 隔离，改走设备能力）；线上部署目录 `/opt/supai/deploy`；只改配置、不重启，“部署”须明确说。
- 2026-11-30｜用户（Task 882）：用户电脑浏览器装了 supai 插件，说里面已登录火山云；Task 882 实测「Chrome 浏览器」设备（gui.browser，租约已批）打开 console.volcengine.com 被重定向到 signin 登录页（未登录/会话过期），需用户在该浏览器重新登录一次后 `browser_call` 才能操作控制台。
- 2026-11-30｜用户语音（Task 882）：宿主机有公网 IP 14.103.36.220，Task 里 ssh 这个公网 IP 即可（不要用 172.31.0.1）。已实测可连：宿主机 hostname `acmol`，内存约 7.7GB 可用约 2.3GB；容器含 supai-*、cf-tunnel；egress 的上游代理是宿主机 `127.0.0.1:10809`；`open.volcengineapi.com` 在宿主机解析到 `100.96.1.20`（CGNAT 内网段，所以被 egress 403）。
- 2026-11-30｜Task 882 已做：宿主机 `.env` 加 `SUPAI_EGRESS_ALLOW=open.volcengineapi.com:443`（备份 `.env.bak.20261130-882`），**尚未重建 egress 容器，未生效**；已生成 WireGuard 密钥 `/etc/wireguard/supai.key`（0600），公钥 `uRxytY6ztnGlsy3hmYD3sIYQLeusjQKb3sJOc0j6mik=`（宿主机没装 wireguard-tools，用 openssl 生成）。
- 2026-11-30｜用户（Task 882）：火山云 / 宿主机类事项不要再找用户，Agent 自己查到；确实找不到才问一次并记录在本节。

（后续答复在此追加。）
