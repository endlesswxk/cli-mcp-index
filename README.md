# CLI / MCP 开放索引

[![链接与数据检查](https://github.com/endlesswxk/cli-mcp-index/actions/workflows/link-check.yml/badge.svg)](https://github.com/endlesswxk/cli-mcp-index/actions/workflows/link-check.yml)

**在线视图：<https://endlesswxk.github.io/cli-mcp-index/>**（人查找 / AI 查询两种模式，直接可切）

记录**哪些平台 / 应用 / 网站已经向 Agent 开放了口子**——主要是官方命令行（CLI），也收平台自己提供的 MCP 服务入口，以及它们的命令名、安装方式、覆盖范围和来源链接。

## 为什么记这个

2025 年下半年开始，一批 SaaS 和协作平台陆续开源官方 CLI，目的很明确：让 AI Agent 能在终端里直接操作它们（飞书 `lark-cli`、钉钉 `dws`、企业微信 `wecom-cli` 几乎是连着几天发布的）。随后 MCP 又成了第二种口子。这类"Agent 入口"变化很快，散落在各家公告里，需要一处集中、可核实的账本。

**和 [mcp.so](https://mcp.so) 的区别**：那边是第三方 MCP 服务器目录，追求尽可能全，收的是社区写的 MCP server；这里记的是**平台方自己开放的入口**（官方 CLI / 官方 MCP），每一条都要能追到官方文档。不收社区 MCP 服务器。

采集原则：

- **只信官方来源**：官网文档或官方 GitHub 仓库；社区实现单独标注 `community`，不混在官方里。
- **每条都带来源链接和核实日期**：`verified_at` 字段，没核实过的进待排查清单，不写进主表。
- **不猜安装命令**：没从官方文档看到确切命令的，写「见官方文档」。
- **CLI 优先**：CLI 能脚本化、能接进管道；MCP 是补充，能用 CLI 解决的场景优先记 CLI。

## 两种视图（可切换）

同一份数据，两副面孔，用页面顶部的 Tab 切换：

| 视图 | 打开方式 | 给谁用 |
| --- | --- | --- |
| **人查找** | 双击 `view/index.html`，或打开 <https://endlesswxk.github.io/cli-mcp-index/> | 搜索框 + 类别/状态筛选 + 「显示待排查」开关，点链接直接看文档 |
| **AI 查询** | 同一个页面的第二个 Tab（在线版直达 `/#ai`），或直接读 `view/index.jsonl` / <https://endlesswxk.github.io/cli-mcp-index/index.jsonl> | JSONL 一行一条、字段固定，粘给 AI 或让 AI 读文件，省 token |

生成物（全部由脚本产出，不要手改）：

```
view/index.html    # 单文件页面，数据内嵌，无外部依赖，可离线打开
view/index.json    # 完整结构化数据
view/index.jsonl   # 一行一条，AI 首选
```

改了 `data/` 之后重新生成：

```powershell
python scripts/build_view.py
```

## 统计

<!-- STATS:BEGIN -->
- 已核实条目：**13**（其中同时提供官方 MCP 的：1）
- 其中官方 CLI：**11**｜社区实现：**1**｜待核实：**1**
- 待排查候选：**71**（待核实线索 12，仅 API 0；附文档链接 71 条）
- 最后更新：2026-12-15
<!-- STATS:END -->

## 登记表

<!-- INDEX:BEGIN -->
| 平台 | 口子 | 命令 | 类别 | 厂商 | 状态 | 说明 | 来源 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Slack | CLI | `slack` | 办公协作 | Salesforce | 官方 | 官方 CLI，用于创建、运行、部署 Slack App，管理 triggers 与 datastore。 | [文档](https://docs.slack.dev/tools/slack-cli/) |
| 企业微信 | CLI | `wecom-cli` | 办公协作 | 腾讯 | 官方 | 官方开源（Rust 实现），覆盖消息、邮件、文档、待办、日程、会议、微盘、通讯录等业务能力。 | [文档](https://open.work.weixin.qq.com/help2/pc/21676) · [仓库](https://github.com/WecomTeam/wecom-cli) |
| 钉钉 | CLI | `dws` | 办公协作 | 阿里巴巴 | 官方 | DingTalk Workspace CLI，官方开源，覆盖 13 个产品共 159 条命令，含 Raw API 直连与服务端 Token 自动管理。 | [文档](https://open.dingtalk.com/dingtalk-cli) · [仓库](https://github.com/DingTalk-Real-AI/dingtalk-workspace-cli) |
| 飞书 / Lark | CLI | `lark-cli` | 办公协作 | 字节跳动 | 官方 | 官方开源的 Agent-Native CLI，覆盖消息、文档、多维表格、表格、日历、邮件、任务、会议等 200+ 命令。 | [文档](https://open.feishu.cn/document/mcp_open_tools/feishu-cli-let-ai-actually-do-your-work-in-feishu) · [仓库](https://github.com/larksuite/cli) |
| Notion | CLI | `notion` | 办公协作 | Notion | 待核实 | 有报道称 Notion 2026 年推出 Developer Platform 并包含 CLI，但尚未从官方文档确认命令名与安装方式。 | [文档](https://developers.notion.com/) |
| Atlassian（Jira / Confluence） | CLI | `acli` | 研发管理 | Atlassian | 官方 | Atlassian 官方 CLI，在终端里操作组织与产品，目前以 Jira 能力为主。 | [文档](https://developer.atlassian.com/cloud/acli/guides/introduction/) |
| Linear | CLI | `linear` | 研发管理 | Linear | 社区 | 无官方 CLI；社区实现较活跃，如 schpet/linear-cli、linearis，均面向 AI Agent 场景输出 JSON。 | [文档](https://github.com/schpet/linear-cli) |
| Figma（Code Connect） | CLI+MCP | `figma connect` | 建站与设计 | Figma | 官方 | 官方 Code Connect CLI，用于连接、发布、取消发布设计组件与代码组件的映射；另有官方 Dev Mode MCP server。 | [文档](https://developers.figma.com/docs/code-connect/quickstart-guide/) · [MCP](https://www.figma.com/blog/introducing-figma-mcp-server/) |
| Webflow | CLI | `webflow` | 建站与设计 | Webflow | 官方 | 官方 CLI，管理 sites / CMS / assets / Webflow Cloud，devlink 可把设计组件导出为本地 React 代码。 | [文档](https://developers.webflow.com/cli/reference/webflow-cli) |
| 火山引擎 | CLI | `ve` | 云与基础设施 | 字节跳动 | 官方 | 统一命令行入口，提供通用 OpenAPI 调用、凭证与 profile 管理、SSO/控制台登录，以及 Skill 与 MCP 能力。 | [文档](https://www.volcengine.com/docs/83927/1176799) · [仓库](https://github.com/volcengine/volcengine-cli) |
| Codex | CLI | `codex` | AI 与模型 | OpenAI | 官方 | 官方开源编码代理 CLI，在终端里读改代码、执行命令、跑可复现的自动化任务。 | [文档](https://github.com/openai/codex) |
| Kimi Code | CLI | `kimi` | AI 与模型 | 月之暗面 Moonshot AI | 官方 | 官方开源终端编码代理，可读写代码、执行 shell、抓取网页，也支持 ACP 编辑器集成。 | [文档](https://github.com/MoonshotAI/kimi-code) |
| OpenAI API | CLI | `openai` | AI 与模型 | OpenAI | 官方 | 官方 API 命令行工具，覆盖 Responses、结构化输出、图像、语音等接口调用。 | [文档](https://developers.openai.com/api/docs/libraries/openai-cli) |
<!-- INDEX:END -->

## 待排查（附文档链接）

只有线索、尚未核实的候选平台。**每条都带官方文档链接**，需要时直接点开核实，不用重新搜索；核实完就把该条从 `data/backlog.yaml` 搬到 `data/registry.yaml`。

<!-- BACKLOG:BEGIN -->
### 办公协作

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Notion | `notion` | 待核实 | 有报道称 2026 年推出 Developer Platform 含 CLI，命令名待确认 | [文档](https://developers.notion.com/) |

### 研发管理

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Asana | — | 待核实 | 目前只见 API/SDK，官方 CLI 待确认 | [文档](https://developers.asana.com/docs) |
| GitHub | `gh` | 待排查 | PR / issue / Actions / release 全覆盖 | [文档](https://cli.github.com/manual/) |
| GitLab | `glab` | 待排查 | MR / issue / CI | [文档](https://gitlab.com/gitlab-org/cli) |
| Gitee | — | 待核实 | 是否已有官方 CLI 待确认 | [文档](https://gitee.com/help) |
| Google Apps Script | `clasp` | 待排查 | 本地开发与推送 Apps Script 项目 | [文档](https://developers.google.com/apps-script/guides/clasp) |
| Postman | `newman` | 待排查 | 集合运行器，CI 里跑接口测试 | [文档](https://github.com/postmanlabs/newman) |
| Trello | — | 待核实 | 官方有 API，CLI 多为社区实现 | [文档](https://developer.atlassian.com/cloud/trello/) |

### 建站与设计

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| 微信小程序 | `miniprogram-ci` | 待排查 | CI 上传与预览；另有微信开发者工具自带 CLI | [文档](https://developers.weixin.qq.com/miniprogram/dev/devtools/ci.html) |
| 支付宝小程序 | — | 待核实 | 开发者工具是否提供官方 CLI 待核实 | [文档](https://opendocs.alipay.com/mini/) |

### 云与基础设施

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| AWS CLI | `aws` | 待排查 | v2 单文件安装，覆盖全部 AWS 服务 | [文档](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) |
| Azure | `az` | 待排查 | 跨平台，含 az devops 等扩展 | [文档](https://learn.microsoft.com/cli/azure/install-azure-cli) |
| Cloudflare Workers | `wrangler` | 待排查 | npm 全局安装，部署 Workers / Pages | [文档](https://developers.cloudflare.com/workers/wrangler/install-and-update/) |
| Fly.io | `flyctl` | 待排查 | 常写作 fly | [文档](https://fly.io/docs/flyctl/install/) |
| Google Cloud | `gcloud` | 待排查 | 另有 gsutil / bq 等子工具 | [文档](https://cloud.google.com/sdk/docs/install) |
| Neon | `neonctl` | 待排查 | Serverless Postgres 管理 | [文档](https://neon.tech/docs/reference/neon-cli) |
| Netlify | `netlify` | 待排查 | 部署与函数开发 | [文档](https://docs.netlify.com/api-and-cli-guides/cli-guides/get-started-with-cli/) |
| Railway | `railway` | 待排查 | 部署与项目管理 | [文档](https://docs.railway.com/guides/cli) |
| Render | — | 待排查 | 是否已有正式 CLI 待确认（曾有 beta） | [文档](https://render.com/docs/cli) |
| Supabase | `supabase` | 待排查 | 本地开发环境 + 迁移 + 部署 | [文档](https://supabase.com/docs/guides/local-development/cli/getting-started) |
| Turso | `turso` | 待排查 | libSQL 边缘数据库 | [文档](https://docs.turso.tech/cli/installation) |
| UCloud | `ucloud` | 待排查 | 官方 CLI | [文档](https://docs.ucloud.cn/developer/cli) |
| Vercel | `vercel` | 待排查 | 部署、环境变量、日志 | [文档](https://vercel.com/docs/cli) |
| 七牛云 | `qshell` | 待排查 | 对象存储命令行工具 | [文档](https://developer.qiniu.com/kodo/1302/qshell) |
| 华为云 | `hcloud` | 待排查 | KooCLI | [文档](https://support.huaweicloud.com/qs-hcli/hcli_02_003.html) |
| 又拍云 | `upx` | 待排查 | 官方开源 Go 实现 | [文档](https://github.com/upyun/upx) |
| 百度智能云 | `bce` | 待核实 | BCE CLI；文档入口需再定位到 CLI 具体页 | [文档](https://cloud.baidu.com/doc/index.html) |
| 腾讯云 | `tccli` | 待排查 | TC-CLI，支持自动补全与多账户 | [文档](https://cloud.tencent.com/document/product/440/34009) |
| 阿里云 | `aliyun` | 待排查 | 覆盖阿里云全量 OpenAPI | [文档](https://help.aliyun.com/zh/cli/) |

### AI 与模型

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Anthropic API | `ant` | 待核实 | 官方 API CLI，形态与命令名待确认 | [文档](https://docs.claude.com/en/api/overview) |
| Anthropic Claude Code | `claude` | 待排查 | 终端编码代理，npm 全局安装 | [文档](https://docs.claude.com/en/docs/claude-code/overview) |
| Cohere | `cohere` | 待排查 | 官方 CLI，聊天与嵌入调试 | [文档](https://docs.cohere.com/) |
| Gemini CLI | `gemini` | 待排查 | Google 官方开源；Qwen Code 等一批工具基于它分支 | [文档](https://github.com/google-gemini/gemini-cli) |
| GitHub Copilot CLI | `copilot` | 待排查 | GA 状态与安装方式待确认 | [文档](https://github.com/github/copilot-cli) |
| Hugging Face | `hf` | 待排查 | 旧命令 huggingface-cli，新版改为 hf | [文档](https://huggingface.co/docs/huggingface_hub/guides/cli) |
| LM Studio | `lms` | 待排查 | 本地模型服务管理 | [文档](https://lmstudio.ai/docs/cli) |
| Ollama | `ollama` | 待排查 | 本地模型 run/pull/serve | [文档](https://docs.ollama.com/cli) |
| Qwen Code | `qwen` | 待排查 | 阿里官方开源，基于 Gemini CLI 分支改造 | [文档](https://github.com/QwenLM/qwen-code) |
| Replicate | `replicate` | 待排查 | 模型运行与版本管理 | [文档](https://github.com/replicate/cli) |
| Z.ai / GLM | — | 待核实 | 智谱侧有命令行相关工具，官方归属待核实 | [文档](https://docs.z.ai/) |
| 豆包 / 方舟 | — | 待核实 | 可能已由火山引擎 ve CLI 覆盖，需确认是否有独立 CLI | [文档](https://www.volcengine.com/docs/82379) |

### 支付与短信

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Adyen | `adyen` | 待排查 | 官方 CLI，商户配置与测试 | [文档](https://docs.adyen.com/) |
| PayPal | — | 待核实 | 是否只有 SDK 待确认 | [文档](https://developer.paypal.com/) |
| Square | — | 待核实 | 是否有正式 CLI 待确认 | [文档](https://developer.squareup.com/docs/cli) |
| Stripe | `stripe` | 待排查 | 本地 webhook 转发、测试数据生成，开发必用 | [文档](https://docs.stripe.com/stripe-cli) |
| Twilio | `twilio` | 待排查 | 短信/语音，支持插件扩展 | [文档](https://www.twilio.com/docs/twilio-cli/quickstart) |

### 数据与监控

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Datadog | `datadog-ci` | 待排查 | CI 可见性、源码映射上传 | [文档](https://docs.datadoghq.com/) |
| Elastic Cloud | `ecctl` | 待排查 | 部署与集群运维 | [文档](https://www.elastic.co/guide/en/ecctl/current/index.html) |
| MongoDB Atlas | `atlas` | 待排查 | 集群与用户管理 | [文档](https://www.mongodb.com/docs/atlas/cli/current/) |
| PagerDuty | `pd` | 待排查 | 官方 Go 实现，on-call 查询 | [文档](https://github.com/PagerDuty/) |
| PlanetScale | `pscale` | 待排查 | 分支、连接、schema 差异 | [文档](https://planetscale.com/docs/reference/planetscale-cli) |
| Sentry | `sentry-cli` | 待排查 | 源码映射上传、release 管理 | [文档](https://docs.sentry.io/product/cli/) |
| Snyk | `snyk` | 待排查 | 依赖漏洞扫描与修复 | [文档](https://docs.snyk.io/snyk-cli) |

### 内容与电商

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Algolia | `algolia` | 待排查 | 索引导入与配置同步 | [文档](https://www.algolia.com/doc/tools/cli/get-started/overview/) |
| BigCommerce | `stencil` | 待排查 | 主题开发 CLI | [文档](https://developer.bigcommerce.com/docs/storefront/stencil/cli/install) |
| Contentful | `contentful` | 待排查 | 官方 contentful-cli，内容迁移与空间管理 | [文档](https://github.com/contentful/contentful-cli) |
| HubSpot | `hs` | 待排查 | 项目管理与开发者工具 | [文档](https://developers.hubspot.com/) |
| Salesforce | `sf` | 待排查 | 原 sfdx，二次改名后统一为 sf | [文档](https://developer.salesforce.com/docs/atlas.en-us.sfdx_cli_reference.meta/sfdx_cli_reference/) |
| Sanity | `sanity` | 待排查 | 内容建模、部署、数据集管理 | [文档](https://www.sanity.io/docs) |
| Shopify | `shopify` | 待排查 | 主题开发、App 脚手架、隧道 | [文档](https://shopify.dev/docs/api/shopify-cli) |
| Wix | `wix` | 待排查 | App 开发与本地调试 | [文档](https://dev.wix.com/docs) |

### 硬件与 IoT

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Arduino | `arduino-cli` | 待排查 | 编译上传统一入口，可脱离 IDE | [文档](https://arduino.github.io/arduino-cli/latest/) |
| Home Assistant | `hass` | 待排查 | 核心管理命令 | [文档](https://www.home-assistant.io/) |
| Particle | `particle` | 待排查 | 设备与固件管理 | [文档](https://docs.particle.io/reference/developer-tools/cli/) |
| SmartThings | `smartthings` | 待排查 | 边缘驱动开发与设备调试 | [文档](https://github.com/SmartThingsCommunity/smartthings-cli) |
| 涂鸦智能 | `tycli` | 待核实 | 官方归属待核实 | [文档](https://developer.tuya.com/en/docs/iot/tycli) |

### 媒体与直播

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Twitch | `twitch` | 待排查 | 事件订阅调试、API 调用 | [文档](https://github.com/twitchdev/twitch-cli) |

### 存储与文件

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Box | `box` | 待排查 | 官方 boxcli | [文档](https://developer.box.com/) |
| Cloudinary | `cld` | 待排查 | 图片/视频资源批量管理 | [文档](https://cloudinary.com/documentation/cloudinary_cli) |
| Dropbox | `dbxcli` | 待排查 | 官方开源命令行客户端 | [文档](https://github.com/dropbox/dbxcli) |
| rclone | `rclone` | 待排查 | 第三方但覆盖 70+ 网盘，归入主表时须标 community | [文档](https://rclone.org/docs/) |
<!-- BACKLOG:END -->

## 给 AI / Agent 用

本仓库就是一个「CLI 索引」，Agent 需要操作某个平台时，先查这里再动手，不要盲目搜网页：

1. 读 `data/registry.yaml` —— 已核实的命令名、安装方式、官方文档链接。
2. 没找到就读 `data/backlog.yaml` —— 候选平台同样带 `docs` 链接，可直接抓取页面确认。
3. 用 `docs` 字段的链接取官方文档，按文档给的方式装和调用。

细节和约定写在 [AGENTS.md](AGENTS.md)。

## 自动检查（CI）

`.github/workflows/link-check.yml` 在 push / PR / 每周一 09:00 自动跑四项检查：

| 任务 | 命令 | 失败会怎样 |
| --- | --- | --- |
| 数据结构 | `python scripts/render_readme.py --check` | 缺字段、类别非法、id 重复 → **红灯** |
| 生成物同步 | 跑 `render_readme.py` / `export_links.py` / `build_view.py` 后 `git diff` | README、LINKS.md、view/ 与 `data/` 不一致 → **红灯** |
| 已核实链接体检 | `python scripts/check_links.py --only registry` | 404/5xx/连不上 → **红灯** |
| 待排查链接体检 | `python scripts/check_links.py --only backlog --warn-only` | 只报警，不拦提交 |

本地跑一遍（Windows 下先设 `PYTHONIOENCODING=utf-8`，否则中文输出乱码）：

```powershell
$env:PYTHONIOENCODING='utf-8'
python scripts/check_links.py --only registry
python scripts/check_links.py --only backlog --warn-only
```

判定口径 —— 不只是"能打开"，还要"内容对得上"：

| 结果 | 含义 | 会让 CI 红吗 |
| --- | --- | --- |
| ok | 2xx，且正文或 `<title>`/meta 里出现平台名、命令名、厂商名 | 否 |
| weak | 能打开，但内容里找不到任何关键词（可能被跳到首页） | 否（告警） |
| shell | 能打开，但正文太短且标题也无关键词（前端渲染壳页） | 否（告警） |
| blocked | 401/403/429，被反爬或需登录 | 否（告警） |
| unreachable | 超时 / DNS / TLS 失败（重试一次仍失败），多与网络地域有关 | 否（告警，`--strict-network` 可升级） |
| broken | 404/410/5xx 等确定性失效 | **registry 红 / backlog 仅告警** |

个别站点从海外 runner 访问会超时或被拦（如国内平台的文档站）。这类条目在 YAML 里加 `check: warn`，链接照旧保留、只降级成 `geo-warn` 告警，不会把 CI 拖红。

检查报告会写进 Actions 的 Job Summary，并作为 `link-check-reports` 附件上传。本地跑不加 `--json-out` 就不落盘。

## 怎么加一条

1. 打开 `data/registry.yaml`，照现有条目补一条（字段定义见 [docs/采集规范.md](docs/采集规范.md)）。
2. 运行 `python scripts/render_readme.py` 重新生成本文件的统计和登记表。
3. `git add -A && git commit -m "add: <平台名>"`。

## 项目结构

```
cli-mcp-index/
├── README.md                  # 本文件（统计与两张表由脚本生成，勿手改标记块内内容）
├── LINKS.md                   # 全部链接总表（export_links.py 生成）
├── AGENTS.md                  # 给 AI Agent 的取用说明
├── docs/采集规范.md            # 字段定义、判定标准、核实流程
├── data/registry.yaml         # 已核实条目（唯一数据源）
├── data/backlog.yaml          # 待排查候选（同样带文档链接）
├── view/index.html            # 人查找视图（单文件，可切到 AI 查询）
├── view/index.jsonl           # AI 查询视图（一行一条）
├── scripts/render_readme.py   # 从数据生成 README 的统计与表格
├── scripts/build_view.py      # 生成 view/ 下的两种视图
├── scripts/check_links.py     # 链接可用性 + 内容匹配检查
├── scripts/export_links.py    # 导出 LINKS.md
└── .github/workflows/link-check.yml   # CI：数据结构 / 同步性 / 链接体检
```

## 判定标准速记

| 情况 | 归到哪 |
| --- | --- |
| 官方发布、官方维护的 CLI | `registry.yaml`，`official: official` |
| 官方没有，但社区维护质量高、有人在用 | `registry.yaml`，`official: community`（说明里写清"无官方"） |
| 只有 API / SDK，没有 CLI | 不进表；如值得记，在 backlog 里备注 `api-only` |
| 有传闻或媒体报道，未见官方文档 | `backlog.yaml`，`status: 待核实` |
