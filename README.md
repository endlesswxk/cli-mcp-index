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
- 已核实条目：**82**（其中同时提供官方 MCP 的：40）
- 其中官方 CLI：**79**｜社区实现：**2**｜待核实：**1**
- 待排查候选：**77**（待核实线索 77，仅 API 0；附文档链接 77 条）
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
| Asana | CLI+MCP | `asana-cli` | 研发管理 | Asana | 官方 | Asana 官方 CLI，用于从终端或脚本读写 Asana API 数据，并面向 AI Agent 场景。 | [文档](https://developers.asana.com/docs/asana-cli) · [MCP](https://developers.asana.com/docs/mcp-server) |
| Atlassian（Jira / Confluence） | CLI | `acli` | 研发管理 | Atlassian | 官方 | Atlassian 官方 CLI，在终端里操作组织与产品，目前以 Jira 能力为主。 | [文档](https://developer.atlassian.com/cloud/acli/guides/introduction/) |
| GitHub | CLI | `gh` | 研发管理 | GitHub | 官方 | GitHub 官方命令行工具，可在终端处理 issue、PR、workflow、release 与 API。 | [文档](https://cli.github.com/manual/) · [仓库](https://github.com/cli/cli) |
| GitLab | CLI | `glab` | 研发管理 | GitLab | 官方 | GitLab 官方 CLI，支持 issue、MR、CI/CD、release、容器仓库等操作。 | [文档](https://docs.gitlab.com/cli/) · [仓库](https://gitlab.com/gitlab-org/cli) |
| Gitee（企业版 MCP Server） | MCP | `mcp-gitee-ent` | 研发管理 | Gitee | 官方 | Gitee 企业版官方 MCP Server（mcp-gitee-ent），覆盖企业信息、任务管理、项目管理、PR 操作与代码评审等场景；未见官方 CLI。 | [文档](https://help.gitee.com/enterprise/ai/mcp-server) · [仓库](https://gitee.com/oschina/mcp-gitee-ent) · [MCP](https://help.gitee.com/enterprise/ai/mcp-server) |
| Google Apps Script | CLI | `clasp` | 研发管理 | Google | 官方 | 在终端开发和管理 Google Apps Script 项目的官方开源 CLI，支持本地开发、push/pull、版本与部署。 | [文档](https://developers.google.com/apps-script/guides/clasp) · [仓库](https://github.com/google/clasp) |
| Postman | CLI | `newman` | 研发管理 | Postman | 官方 | Postman 官方命令行 collection runner，可在 CI/CD 中运行测试 Postman 集合。 | [文档](https://github.com/postmanlabs/newman) |
| Linear | CLI | `linear` | 研发管理 | Linear | 社区 | 无官方 CLI；社区实现较活跃，如 schpet/linear-cli、linearis，均面向 AI Agent 场景输出 JSON。 | [文档](https://github.com/schpet/linear-cli) |
| Figma（Code Connect） | CLI+MCP | `figma connect` | 建站与设计 | Figma | 官方 | 官方 Code Connect CLI，用于连接、发布、取消发布设计组件与代码组件的映射；另有官方 Dev Mode MCP server。 | [文档](https://developers.figma.com/docs/code-connect/quickstart-guide/) · [MCP](https://www.figma.com/blog/introducing-figma-mcp-server/) |
| Webflow | CLI | `webflow` | 建站与设计 | Webflow | 官方 | 官方 CLI，管理 sites / CMS / assets / Webflow Cloud，devlink 可把设计组件导出为本地 React 代码。 | [文档](https://developers.webflow.com/cli/reference/webflow-cli) |
| 微信小程序 | CLI | `miniprogram-ci` | 建站与设计 | 腾讯微信 | 官方 | 从微信开发者工具抽离的官方编译模块，可通过命令行或 Node 脚本上传、预览小程序代码与构建 npm。 | [文档](https://developers.weixin.qq.com/miniprogram/dev/devtools/ci.html) |
| 支付宝小程序 | CLI | `minidev` | 建站与设计 | 支付宝 / 蚂蚁集团 | 官方 | 支付宝小程序官方开发 CLI（minidev），支持创建项目、本地构建、真机预览/调试、上传提审及 Node.js API 调用。 | [文档](https://opendoc.alipay.com/mini/02q17j?pathHash=c8856bdf) |
| AWS CLI | CLI+MCP | `aws` | 云与基础设施 | Amazon Web Services | 官方 | AWS 官方命令行工具，用于在本地终端管理 AWS 服务与资源，覆盖全量 AWS 服务。 | [文档](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) · [仓库](https://github.com/aws/aws-cli) · [MCP](https://awslabs.github.io/mcp/) |
| Azure | CLI+MCP | `az` | 云与基础设施 | Microsoft | 官方 | Azure 官方跨平台 CLI，可在 Windows、Linux、macOS 及 Docker/Cloud Shell 中管理 Azure。 | [文档](https://learn.microsoft.com/cli/azure/install-azure-cli) · [MCP](https://learn.microsoft.com/azure/developer/azure-mcp-server/overview) |
| Cloudflare Workers | CLI+MCP | `wrangler` | 云与基础设施 | Cloudflare | 官方 | Cloudflare 官方 CLI，用于构建、开发、测试和部署 Workers / Pages 等项目。 | [文档](https://developers.cloudflare.com/workers/wrangler/install-and-update/) · [仓库](https://github.com/cloudflare/workers-sdk/tree/main/packages/wrangler) · [MCP](https://github.com/cloudflare/mcp-server-cloudflare) |
| Fly.io | CLI+MCP | `flyctl` | 云与基础设施 | Fly.io | 官方 | Fly.io 官方 CLI，用于创建账号、部署和管理应用、托管 Postgres 等资源。 | [文档](https://fly.io/docs/flyctl/install/) · [MCP](https://mcp.fly.io/guide.md) |
| Google Cloud | CLI+MCP | `gcloud` | 云与基础设施 | Google | 官方 | Google Cloud 官方 CLI，用于管理 Google Cloud 资源、初始化配置及运行 gcloud 命令；另含 gsutil / bq 等子工具。 | [文档](https://cloud.google.com/sdk/docs/install) · [MCP](https://docs.cloud.google.com/mcp/overview) |
| Neon | CLI+MCP | `neon` | 云与基础设施 | Neon | 官方 | Neon 官方终端工具，用于管理 Serverless Postgres 的项目、分支、数据库、角色与连接串。 | [文档](https://neon.com/docs/reference/neon-cli) · [仓库](https://github.com/neondatabase/neon-pkgs/tree/main/packages/cli) · [MCP](https://neon.com/docs/ai/neon-mcp-server) |
| Netlify | CLI+MCP | `netlify` | 云与基础设施 | Netlify | 官方 | Netlify 官方 CLI，支持本地开发、本地构建、站点部署及环境变量管理。 | [文档](https://docs.netlify.com/api-and-cli-guides/cli-guides/get-started-with-cli/) · [仓库](https://github.com/netlify/cli) · [MCP](https://docs.netlify.com/build/build-with-ai/agent-setup-overview/) |
| Railway | CLI+MCP | `railway` | 云与基础设施 | Railway | 官方 | Railway 官方 CLI，用于在命令行管理 Railway 项目、部署、服务、变量、日志及网络。 | [文档](https://docs.railway.com/guides/cli) · [仓库](https://github.com/railwayapp/cli) · [MCP](https://docs.railway.com/cli/mcp) |
| Render | CLI+MCP | `render` | 云与基础设施 | Render | 官方 | Render 官方 CLI，用于管理 Render 服务与数据存储、触发部署、查看日志及校验 Blueprint。 | [文档](https://render.com/docs/cli) · [仓库](https://github.com/render-oss/cli) · [MCP](https://render.com/docs/mcp-server) |
| Supabase | CLI+MCP | `supabase` | 云与基础设施 | Supabase | 官方 | Supabase 官方 CLI，用于本地运行 Supabase 栈、连接托管项目并配置 CI/CD 工作流。 | [文档](https://supabase.com/docs/guides/local-development/cli/getting-started) · [仓库](https://github.com/supabase/cli) · [MCP](https://supabase.com/docs/guides/getting-started/mcp) |
| Turso | CLI+MCP | `turso` | 云与基础设施 | Turso | 官方 | Turso 官方 CLI，用于管理 libSQL 数据库、API Token、组织及启动数据库 shell。 | [文档](https://docs.turso.tech/cli/installation) · [仓库](https://github.com/tursodatabase/turso-cli) · [MCP](https://docs.turso.tech/integrations/mcp) |
| UCloud | CLI | `ucloud` | 云与基础设施 | UCloud（优刻得） | 官方 | UCloud CLI 基于 ucloud-sdk-go 调用 OpenAPI，为管理 UCloud 平台资源和服务提供一致的操作接口。 | [文档](https://docs.ucloud.cn/cli/intro) · [仓库](https://github.com/ucloud/ucloud-cli) |
| Vercel | CLI+MCP | `vercel` | 云与基础设施 | Vercel | 官方 | Vercel 官方 CLI，可在终端管理项目、部署、日志、域名、DNS、证书与环境变量。 | [文档](https://vercel.com/docs/cli) · [MCP](https://vercel.com/docs/cli/mcp) |
| 七牛云 | CLI | `qshell` | 云与基础设施 | 七牛云 | 官方 | Qshell 基于七牛公开 API 的命令行工具，覆盖对象存储、CDN 等常用操作的便捷命令。 | [文档](https://developer.qiniu.com/kodo/1302/qshell) · [仓库](https://github.com/qiniu/qshell) |
| 华为云 | CLI | `hcloud` | 云与基础设施 | 华为云 | 官方 | 华为云命令行工具 KooCLI，通过 hcloud 命令调用华为云 API 管理云资源。 | [文档](https://support.huaweicloud.com/qs-hcli/hcli_02_003.html) |
| 又拍云 | CLI | `upx` | 云与基础设施 | 又拍云 | 官方 | 又拍云官方开源命令行工具，支持云存储上传、下载、增量同步、删除及 CDN 缓存刷新。 | [文档](https://github.com/upyun/upx) |
| 火山引擎 | CLI | `ve` | 云与基础设施 | 字节跳动 | 官方 | 统一命令行入口，提供通用 OpenAPI 调用、凭证与 profile 管理、SSO/控制台登录，以及 Skill 与 MCP 能力。 | [文档](https://www.volcengine.com/docs/83927/1176799) · [仓库](https://github.com/volcengine/volcengine-cli) |
| 百度智能云 | CLI | `bce` | 云与基础设施 | 百度智能云 | 官方 | 百度云统一命令行工具 BCE CLI，可调用百度云 API 管理 BCC、VPC、EIP、BLB 等资源。 | [文档](https://github.com/baidubce/bce-cli) |
| 腾讯云 | CLI | `tccli` | 云与基础设施 | 腾讯云 | 官方 | TCCLI 是管理腾讯云资源的统一命令行工具，可调用云 API 完成配置、管理与自动化，支持多账户与自动补全。 | [文档](https://cloud.tencent.com/document/product/440/34011) · [仓库](https://github.com/TencentCloud/tencentcloud-cli) |
| 阿里云 | CLI | `aliyun` | 云与基础设施 | 阿里云 | 官方 | 阿里云开源跨平台命令行工具，可在终端管理阿里云资源并编写自动化脚本，覆盖全量 OpenAPI。 | [文档](https://help.aliyun.com/zh/cli/) · [仓库](https://github.com/aliyun/aliyun-cli) |
| Anthropic API | CLI | `ant` | AI 与模型 | Anthropic | 官方 | Anthropic 官方 Claude API 命令行工具，支持脚本化与交互式调用全部 API 资源。 | [文档](https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart) · [仓库](https://github.com/anthropics/anthropic-cli) |
| Anthropic Claude Code | CLI+MCP | `claude` | AI 与模型 | Anthropic | 官方 | Anthropic 官方智能体编码 CLI，可读写代码库、执行命令并通过 MCP 扩展工具。 | [文档](https://code.claude.com/docs/en/overview) · [仓库](https://github.com/anthropics/claude-code) · [MCP](https://code.claude.com/docs/en/mcp#use-claude-code-as-an-mcp-server) |
| Antigravity CLI | CLI | `agy` | AI 与模型 | Google | 官方 | Google Antigravity 的终端编码代理 CLI（命令 agy），支持多 Agent、swarm、headless -p、MCP 管理等。 | [文档](https://antigravity.google/docs/cli/reference/) · [仓库](https://github.com/google-antigravity/antigravity-cli) |
| Codex | CLI | `codex` | AI 与模型 | OpenAI | 官方 | 官方开源编码代理 CLI，在终端里读改代码、执行命令、跑可复现的自动化任务。 | [文档](https://github.com/openai/codex) |
| Cohere | CLI+MCP | `co` | AI 与模型 | Cohere | 官方 | Cohere 官方平台 CLI（命令名 co），用于登录、管理 API Key 和运行 finetune。 | [文档](https://docs.cohere.com/reference/command) · [MCP](https://docs.cohere.com/_mcp/server) |
| Gemini CLI | CLI | `gemini` | AI 与模型 | Google | 官方 | Google 官方开源终端 AI 编码代理，可读写代码、执行任务并接入 MCP 工具。 | [文档](https://geminicli.com/docs/get-started/installation) · [仓库](https://github.com/google-gemini/gemini-cli) |
| GitHub Copilot CLI | CLI+MCP | `copilot` | AI 与模型 | GitHub | 官方 | GitHub 官方终端 Copilot 编码代理，支持交互/程序化使用并默认集成 GitHub MCP。 | [文档](https://docs.github.com/copilot/concepts/agents/about-copilot-cli) · [仓库](https://github.com/github/copilot-cli) · [MCP](https://github.com/github/github-mcp-server) |
| Hugging Face | CLI+MCP | `hf` | AI 与模型 | Hugging Face | 官方 | Hugging Face 官方 Hub 命令行工具，用于登录、管理仓库、上传下载模型/数据集及 Spaces。 | [文档](https://huggingface.co/docs/huggingface_hub/guides/cli) · [仓库](https://github.com/huggingface/huggingface_hub) · [MCP](https://huggingface.co/mcp) |
| Kimi Code | CLI | `kimi` | AI 与模型 | 月之暗面 Moonshot AI | 官方 | 官方开源终端编码代理，可读写代码、执行 shell、抓取网页，也支持 ACP 编辑器集成。 | [文档](https://github.com/MoonshotAI/kimi-code) |
| LM Studio | CLI | `lms` | AI 与模型 | LM Studio | 官方 | LM Studio 官方随桌面应用附带的 lms 命令行工具，用于管理本地模型、服务、运行时与 LM Link。 | [文档](https://lmstudio.ai/docs/cli) · [仓库](https://github.com/lmstudio-ai/lms) |
| Ollama | CLI | `ollama` | AI 与模型 | Ollama | 官方 | Ollama 官方本地/云端模型 CLI，可运行模型、下载管理模型并启动编码代理集成。 | [文档](https://docs.ollama.com/cli) · [仓库](https://github.com/ollama/ollama) |
| OpenAI API | CLI | `openai` | AI 与模型 | OpenAI | 官方 | 官方 API 命令行工具，覆盖 Responses、结构化输出、图像、语音等接口调用。 | [文档](https://developers.openai.com/api/docs/libraries/openai-cli) |
| Qwen Code | CLI | `qwen` | AI 与模型 | 阿里巴巴（Qwen） | 官方 | Qwen 官方开源终端 AI 编码代理，支持多种模型协议并扩展到桌面/Web/IM。 | [文档](https://qwenlm.github.io/qwen-code-docs/en/users/overview) · [仓库](https://github.com/QwenLM/qwen-code) |
| Replicate | CLI+MCP | `replicate` | AI 与模型 | Replicate | 官方 | Replicate 官方命令行工具，用于运行模型预测、训练及管理模型与硬件。 | [文档](https://github.com/replicate/cli) · [MCP](https://replicate.com/docs/reference/mcp) |
| Z.ai / GLM | CLI+MCP | `coding-helper` | AI 与模型 | Z.ai（智谱 GLM） | 官方 | 智谱 GLM Coding Plan 官方配置助手 CLI（coding-helper / chelper），并官方提供 Vision / Web Reader / Web Search / Zread 等 MCP server。 | [文档](https://docs.z.ai/devpack/extension/coding-tool-helper) · [MCP](https://docs.z.ai/devpack/mcp/vision-mcp-server) |
| 火山方舟（豆包） Ark CLI | CLI | `arkcli` | AI 与模型 | 字节跳动 / 火山引擎 | 官方 | 火山方舟平台官方命令行工具，支持模型调用、图片/视频生成、多模态理解、Endpoint 部署、精调、用量账单查询与 Coding Plan / Agent 配置。 | [文档](https://github.com/volcengine/ark-cli) |
| Adyen | MCP | `npx @adyen/mcp` | 支付与短信 | Adyen | 官方 | Adyen 官方 MCP server（alpha），让 LLM 通过工具调用 Checkout / Management API（支付链接、退款、终端与 webhook 管理等）；未见通用操作型 CLI。 | [文档](https://docs.adyen.com/development-resources/mcp-server/) · [仓库](https://github.com/Adyen/adyen-mcp) · [MCP](https://docs.adyen.com/development-resources/mcp-server/) |
| Square | CLI+MCP | `square` | 支付与短信 | Square | 官方 | Square 官方 CLI（Beta），为开发者与 AI Agent 提供公共 Square API 的命令行访问。 | [文档](https://developer.squareup.com/docs/cli) · [仓库](https://github.com/square/cli) · [MCP](https://developer.squareup.com/docs/mcp) |
| Stripe | CLI+MCP | `stripe` | 支付与短信 | Stripe | 官方 | Stripe 官方命令行工具，用于管理 Stripe 集成、测试 webhook、触发事件、查看 API 日志和操作 API 对象。 | [文档](https://docs.stripe.com/stripe-cli) · [仓库](https://github.com/stripe/stripe-cli) · [MCP](https://docs.stripe.com/mcp) |
| Twilio | CLI | `twilio` | 支付与短信 | Twilio | 官方 | Twilio 官方 CLI，可在终端管理 Twilio 资源、调用 API、处理电话号码与插件。 | [文档](https://www.twilio.com/docs/twilio-cli/quickstart) · [仓库](https://github.com/twilio/twilio-cli) |
| Datadog | CLI+MCP | `datadog-ci` | 数据与监控 | Datadog | 官方 | Datadog 官方 CI/CD 集成 CLI，用于在流水线中集成 Datadog 产品、CI 可见性与源码映射上传。 | [文档](https://github.com/DataDog/datadog-ci) · [MCP](https://docs.datadoghq.com/mcp_server/) |
| Elastic Cloud | CLI | `ecctl` | 数据与监控 | Elastic | 官方 | Elastic 官方 CLI，用于操作 Elastic Cloud 与 Elastic Cloud Enterprise（ECE）API，进行部署与集群运维。 | [文档](https://www.elastic.co/docs/reference/ecctl) · [仓库](https://github.com/elastic/ecctl) |
| MongoDB Atlas | CLI+MCP | `atlas` | 数据与监控 | MongoDB | 官方 | Atlas CLI 是 MongoDB 官方为 MongoDB Atlas 打造的命令行工具，可管理集群、用户与项目。 | [文档](https://www.mongodb.com/docs/atlas/cli/current/) · [仓库](https://github.com/mongodb/mongodb-atlas-cli) · [MCP](https://www.mongodb.com/docs/mcp-server/overview) |
| PagerDuty | CLI+MCP | `pd` | 数据与监控 | PagerDuty | 官方 | PagerDuty 官方 go-pagerduty 仓库自带的 pd CLI，用于查询和管理 on-call、事件与服务。 | [文档](https://github.com/PagerDuty/go-pagerduty#cli) · [仓库](https://github.com/PagerDuty/go-pagerduty) · [MCP](https://support.pagerduty.com/main/docs/pagerduty-mcp-server) |
| PlanetScale | CLI+MCP | `pscale` | 数据与监控 | PlanetScale | 官方 | PlanetScale 官方 CLI，用于管理数据库分支、连接、schema 差异与部署请求。 | [文档](https://planetscale.com/docs/reference/planetscale-cli) · [仓库](https://github.com/planetscale/cli) · [MCP](https://planetscale.com/docs/connect/mcp) |
| Sentry | CLI+MCP | `sentry` | 数据与监控 | Sentry | 官方 | Sentry 官方 CLI（v4，命令名 sentry），用于源码映射上传、release 管理、调试与 MCP 启动。 | [文档](https://docs.sentry.io/product/cli/) · [仓库](https://github.com/getsentry/toolkit) · [MCP](https://cli.sentry.dev/commands/mcp/) |
| Snyk | CLI+MCP | `snyk` | 数据与监控 | Snyk | 官方 | Snyk 官方 CLI，用于从命令行扫描和监控项目依赖漏洞并辅助修复。 | [文档](https://docs.snyk.io/developer-tools/snyk-cli/overview) · [仓库](https://github.com/snyk/cli) · [MCP](https://docs.snyk.io/developer-tools/ai-and-agent-access) |
| Algolia | CLI+MCP | `algolia` | 内容与电商 | Algolia | 官方 | Algolia 官方 CLI，可在终端调用 Algolia API，进行索引导入与配置同步。 | [文档](https://www.algolia.com/doc/tools/cli/get-started/overview/) · [仓库](https://github.com/algolia/cli) · [MCP](https://www.algolia.com/doc/guides/model-context-protocol) |
| BigCommerce | CLI+MCP | `stencil` | 内容与电商 | BigCommerce | 官方 | BigCommerce 官方主题开发 CLI Stencil，可在本地编辑、预览和推送店面主题。 | [文档](https://developer.bigcommerce.com/docs/storefront/stencil/cli/install) · [仓库](https://github.com/bigcommerce/stencil-cli) · [MCP](https://docs.bigcommerce.com/mcp) |
| Contentful | CLI+MCP | `contentful` | 内容与电商 | Contentful | 官方 | Contentful 官方 CLI，可在终端管理内容空间、迁移与内容建模。 | [文档](https://www.contentful.com/developers/docs/tutorials/cli/) · [仓库](https://github.com/contentful/contentful-cli) · [MCP](https://www.contentful.com/developers/docs/tutorials/mcp/) |
| HubSpot | CLI+MCP | `hs` | 内容与电商 | HubSpot | 官方 | HubSpot 官方 CLI，用于将本地开发环境连接到 HubSpot 并管理项目与开发者工具。 | [文档](https://developers.hubspot.com/docs/developer-tooling/local-development/hubspot-cli/install-the-cli) · [仓库](https://github.com/HubSpot/hubspot-cli) · [MCP](https://developers.hubspot.com/docs/developer-tooling/local-development/developer-mcp/setup.md) |
| Salesforce | CLI+MCP | `sf` | 内容与电商 | Salesforce | 官方 | Salesforce 官方 CLI（原 sfdx），用于管理组织、部署元数据与开发 Salesforce 应用。 | [文档](https://github.com/salesforcecli/cli) · [MCP](https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/salesforce-mcp-server.html) |
| Sanity | CLI+MCP | `sanity` | 内容与电商 | Sanity | 官方 | Sanity 官方 CLI，用于从终端操作 Sanity 生态，覆盖内容建模、Studio 脚手架、部署与数据集管理。 | [文档](https://www.sanity.io/docs/apis-and-sdks/cli) · [仓库](https://github.com/sanity-io/sanity) · [MCP](https://www.sanity.io/docs/ai/mcp-server) |
| Shopify | CLI+MCP | `shopify` | 内容与电商 | Shopify | 官方 | Shopify 官方 CLI，用于生成和维护 Shopify 应用、主题及自定义店面。 | [文档](https://shopify.dev/docs/api/shopify-cli) · [仓库](https://github.com/Shopify/cli) · [MCP](https://shopify.dev/docs/apps/build/ai-toolkit) |
| Wix | CLI+MCP | `wix` | 内容与电商 | Wix | 官方 | Wix 官方 CLI，提供全局命令用于 Wix 站点开发、本地调试与 Git 集成。 | [文档](https://dev.wix.com/docs/wix-cli/command-reference/introduction) · [MCP](https://dev.wix.com/docs/overview/ai-the-wix-platform/the-wix-mcp) |
| Arduino | CLI | `arduino-cli` | 硬件与 IoT | Arduino SA | 官方 | Arduino 官方一体化命令行工具，提供开发板/库管理、草图编译、板卡检测与上传功能。 | [文档](https://arduino.github.io/arduino-cli/1.6/installation/) · [仓库](https://github.com/arduino/arduino-cli) |
| Home Assistant | CLI+MCP | `ha` | 硬件与 IoT | Home Assistant / Open Home Foundation | 官方 | Home Assistant 官方 Supervisor 命令行接口，可管理 Core、应用、备份、网络、主机与系统信息。 | [文档](https://github.com/home-assistant/cli) · [MCP](https://www.home-assistant.io/integrations/mcp_server/) |
| Particle | CLI | `particle` | 硬件与 IoT | Particle Industries | 官方 | Particle 官方命令行工具，用于与 Particle 设备及 Device Cloud 交互，管理设备、编译和烧录固件。 | [文档](https://docs.particle.io/reference/developer-tools/cli/) · [仓库](https://github.com/particle-iot/particle-cli) |
| SmartThings | CLI | `smartthings` | 硬件与 IoT | SmartThings（Samsung） | 官方 | SmartThings 官方 CLI，用于开发 SmartApps、Edge 驱动、设备配置并调用 SmartThings REST API。 | [文档](https://developer.smartthings.com/docs/sdks/cli) · [仓库](https://github.com/SmartThingsCommunity/smartthings-cli) |
| 涂鸦智能 | CLI | `tuya` | 硬件与 IoT | 涂鸦智能（Tuya） | 官方 | 涂鸦官方开源 IoT 设备管理 CLI，基于 Enduser API，支持 3000+ 品类设备查询、控制、通知、统计数据与实时事件订阅，支持 --json 输出。 | [文档](https://github.com/tuya/tuya-smart-control-cli) |
| Twitch | CLI | `twitch` | 媒体与直播 | Twitch | 官方 | Twitch 官方开发用 CLI，支持 API 调用、EventSub 事件、模拟 API、令牌与配置管理。 | [文档](https://github.com/twitchdev/twitch-cli) |
| Box | CLI+MCP | `box` | 存储与文件 | Box | 官方 | Box 官方 npm 命令行工具，可在终端、脚本和 AI Agent 中管理 Box 内容与自动化任务。 | [文档](https://developer.box.com/guides/cli/) · [仓库](https://github.com/box/boxcli) · [MCP](https://developer.box.com/guides/box-mcp/) |
| Cloudinary | CLI | `cld` | 存储与文件 | Cloudinary | 官方 | Cloudinary 官方 CLI，可调用 Admin/Upload/Collections API 并在本地执行上传、同步、迁移等操作。 | [文档](https://cloudinary.com/documentation/cloudinary_cli) · [仓库](https://github.com/cloudinary/cloudinary-cli) |
| Dropbox | CLI | `dbxcli` | 存储与文件 | Dropbox | 官方 | Dropbox 官方 GitHub 组织内的开源命令行工具，用于在终端管理文件、共享链接与团队工作流。 | [文档](https://github.com/dropbox/dbxcli) |
| rclone | CLI | `rclone` | 存储与文件 | rclone 项目 | 社区 | 开源命令行云存储同步与管理工具，支持 Dropbox、Box、S3、Google Drive 等 70+ 远端存储。 | [文档](https://rclone.org/docs/) · [仓库](https://github.com/rclone/rclone) |
<!-- INDEX:END -->

## 待排查（附文档链接）

只有线索、尚未核实的候选平台。**每条都带官方文档链接**，需要时直接点开核实，不用重新搜索；核实完就把该条从 `data/backlog.yaml` 搬到 `data/registry.yaml`。

<!-- BACKLOG:BEGIN -->
### 办公协作

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Airtable | — | 待核实 | 官方 GitHub 组织仓库 Airtable/airtable-mcp-cli（The official Airtable CLI.）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/Airtable/airtable-mcp-cli) |
| Intercom | — | 待核实 | 官方 GitHub 组织仓库 intercom/intercom-mcp-server（Intercom MCP Server documentation）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/intercom/intercom-mcp-server) |
| Monday.com | — | 待核实 | 官方 GitHub 组织仓库 mondaycom/mcp、mondaycom/monday-apps-cli（Enable AI agents to work reliably - giving them s…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/mondaycom/mcp) |
| Zoom | — | 待核实 | 官方 GitHub 组织仓库 zoom/zoom-blueprint-cli（Zoom Blueprint CLI is a template-driven command-l…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/zoom/zoom-blueprint-cli) |

### 研发管理

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Buildkite | — | 待核实 | MCP Registry 官方命名空间 io.github.buildkite/buildkite-mcp-server（MCP server exposing Buildkite API data (pipelines, builds, jobs, test…）；官方 GitHub 组织仓库 buildkite/cli、buildkite/buildkite-mcp-server（A command line interface for Buildkite.）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/buildkite/buildkite-mcp-server) |
| CircleCI | — | 待核实 | 官方 GitHub 组织仓库 CircleCI-Public/circleci-cli、CircleCI-Public/mcp-server-circleci、CircleCI-Public/circleci-mcp-cookbook、CircleCI-Public/circleci-cli-orb（Use CircleCI from the command line）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/CircleCI-Public/circleci-cli) |
| JFrog | — | 待核实 | MCP Registry 官方命名空间 io.github.jfrog/jfrog-mcp-server（MCP Server for JFrog, providing tools for development and artifact ma…）；官方 GitHub 组织仓库 jfrog/jfrog-cli、jfrog/mcp-jfrog、jfrog/jfrog-cli-plugins-reg、jfrog/jfrog-cli-core（JFrog CLI is a client that provides a simple inte…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/jfrog/jfrog-mcp-server) |
| LaunchDarkly | — | 待核实 | 官方 GitHub 组织仓库 launchdarkly/mcp-server（LaunchDarkly's locally hostable Model Context Pro…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/launchdarkly/mcp-server) |
| SonarQube / SonarSource | — | 待核实 | MCP Registry 官方命名空间 io.github.SonarSource/sonarqube-mcp-server（Analyze code quality and security with SonarQube Server or Cloud dire…）；官方 GitHub 组织仓库 SonarSource/sonarqube-mcp-server、SonarSource/sonar-scanner-cli、SonarSource/sonarqube-cli、SonarSource/sonar-scanner-cli-docker（Official SonarQube MCP Server for code quality an…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/SonarSource/sonarqube-mcp-server) |
| Sourcegraph | — | 待核实 | MCP Registry 官方命名空间 io.github.sourcegraph/mcp（Sourcegraph code search, semantic search, go-to-definition, find-refe…）；官方 GitHub 组织仓库 sourcegraph/src-cli、sourcegraph/homebrew-src-cli、sourcegraph/sourcegraph-mcp-library、sourcegraph/src-cli-v2（Sourcegraph CLI）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/sourcegraph-community/mcpregistry) |

### 建站与设计

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Canva | — | 待核实 | MCP Registry 官方命名空间 com.canva.mcp/mcp（Create, search, edit, and export designs and assets from Canva.）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://www.canva.dev/docs/) |
| Miro | — | 待核实 | MCP Registry 官方命名空间 io.github.miroapp/mcp-server（Official Miro MCP server - Supports context to code and creating diag…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/miroapp/miro-ai) |
| Retool | — | 待核实 | 官方 GitHub 组织仓库 tryretool/retool-cli；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/tryretool/retool-cli) |
| Sketch | — | 待核实 | 官方 GitHub 组织仓库 sketch-hq/sketch-mcp-bundle（The official Sketch MCP Server）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/sketch-hq/sketch-mcp-bundle) |
| WordPress.com / Automattic | — | 待核实 | 官方 GitHub 组织仓库 Automattic/mcp-wordpress-remote、Automattic/WordPress-CLI-Importer、Automattic/WordPress-CLI-Exporter、Automattic/wordpress-reader-mcp；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/Automattic/mcp-wordpress-remote) |

### 云与基础设施

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Akamai | — | 待核实 | 官方 GitHub 组织仓库 akamai/cli、akamai/cli-purge、akamai/cli-property-manager、akamai/cli-terraform（Manage and configure Akamai from the Command Line.）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/akamai/cli) |
| Deno | — | 待核实 | 官方 GitHub 组织仓库 denoland/deploy-cli（CLI for deploy）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/denoland/deploy-cli) |
| DigitalOcean | — | 待核实 | 官方 GitHub 组织仓库 digitalocean/doctl（The official command line interface for the Digit…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/digitalocean/doctl) |
| Docker | — | 待核实 | 官方 GitHub 组织仓库 docker/cli、docker/mcp-gateway、docker/mcp-registry、docker/scout-cli（The Docker CLI）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/docker/cli) |
| Fastly | — | 待核实 | 官方 GitHub 组织仓库 fastly/cli、fastly/mcp、fastly/edge-mcp（Build, deploy and configure Fastly services from…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/fastly/cli) |
| HashiCorp Terraform | — | 待核实 | MCP Registry 官方命名空间 io.github.hashicorp/terraform-mcp-server（Generate more accurate Terraform and automate workflows for HCP Terra…）；官方 GitHub 组织仓库 hashicorp/terraform、hashicorp/terraform-mcp-server、hashicorp/vault-mcp-server、hashicorp/tfctl-cli（Terraform enables you to safely and predictably c…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/hashicorp/terraform-mcp-server) |
| Heroku | — | 待核实 | 官方 GitHub 组织仓库 heroku/cli、heroku/heroku-mcp-server、heroku/heroku-cli-util、heroku/heroku-buildpack-cli（Heroku CLI）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/heroku/cli) |
| Hetzner Cloud | — | 待核实 | 官方 GitHub 组织仓库 hetznercloud/cli（A command-line interface for Hetzner Cloud）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/hetznercloud/cli) |
| IBM Cloud | — | 待核实 | 官方 GitHub 组织仓库 IBM/ibmcloud-cos-cli、IBM/actions-ibmcloud-cli；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/IBM/ibmcloud-cos-cli) |
| Linode | — | 待核实 | 官方 GitHub 组织仓库 linode/linode-cli、linode/homebrew-cli、linode/mcp-cluster-api（The official Linode command line interface.）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/linode/linode-cli) |
| OVHcloud | — | 待核实 | MCP Registry 官方命名空间 com.ovhcloud.eu.mcp/api（Official MCP server for managing OVHcloud infrastructures, services &…）；官方 GitHub 组织仓库 ovh/ovhcloud-cli、ovh/okms-cli、ovh/ovhdata-cli（☀ Official Command Line Interface to manage your…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/ovh/ovhcloud-cli) |
| Oracle Cloud | — | 待核实 | 官方 GitHub 组织仓库 oracle/oci-cli、oracle/mcp、oracle/ojet-cli、oracle/coherence-cli（Command Line Interface for Oracle Cloud Infrastru…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/oracle/oci-cli) |
| Scaleway | — | 待核实 | MCP Registry 官方命名空间 io.github.scaleway/scaleway-mcp（Scaleway MCP server for interacting with the Scaleway APIs）；官方 GitHub 组织仓库 scaleway/scaleway-cli（Command Line Interface for Scaleway）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://cli.scaleway.com/) |
| Vultr | — | 待核实 | 官方 GitHub 组织仓库 vultr/vultr-cli、vultr/homebrew-vultr-cli、vultr/vultr-mcp（Official command line tool for Vultr services）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/vultr/vultr-cli) |

### AI 与模型

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| AssemblyAI | — | 待核实 | 官方 GitHub 组织仓库 AssemblyAI/cli、AssemblyAI/assemblyai-mcp（AssemblyAI CLI）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/AssemblyAI/cli) |
| Deepgram | — | 待核实 | 官方 GitHub 组织仓库 deepgram/cli、deepgram/mcp（Official Deepgram CLI — speech-to-text, text-to-s…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/deepgram/cli) |
| ElevenLabs | — | 待核实 | 官方 GitHub 组织仓库 elevenlabs/cli、elevenlabs/elevenlabs-agents-mcp-app（Command Line Interface to interact with ElevenLab…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/elevenlabs/cli) |
| Groq | — | 待核实 | 官方 GitHub 组织仓库 groq/compound-mcp-server、groq/groq-mcp-server（Groq Compound Beta MCP Server）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/groq/compound-mcp-server) |
| MiniMax | — | 待核实 | 官方 GitHub 组织仓库 MiniMax-AI/cli、MiniMax-AI/MiniMax-MCP、MiniMax-AI/MiniMax-MCP-JS、MiniMax-AI/MiniMax-Coding-Plan-MCP（Generate text, images, video, speech, and music b…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/MiniMax-AI/cli) |
| Mistral AI | — | 待核实 | 官方 GitHub 组织仓库 mistralai/cli；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/mistralai/cli) |
| ModelScope | — | 待核实 | MCP Registry 官方命名空间 io.github.modelscope/funasr-mcp（Transcribe local audio with FunASR and SenseVoice using private, on-d…）；官方 GitHub 组织仓库 modelscope/mcp-central、modelscope/modelscope-mcp-server（Collection of model-centric MCP servers）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/modelscope/FunASR/tree/main/examples/mcp_server) |
| Perplexity | — | 待核实 | MCP Registry 官方命名空间 io.github.perplexityai/mcp-server（Real-time web search, reasoning, and research through Perplexity's API）；官方 GitHub 组织仓库 perplexityai/perplexity-cli；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/perplexityai/perplexity-cli) |
| SiliconFlow | — | 待核实 | 官方 GitHub 组织仓库 siliconflow/bizyair-cli、siliconflow/siliconcloud-cli；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/siliconflow/bizyair-cli) |

### 支付与短信

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Brevo | — | 待核实 | 官方 GitHub 组织仓库 getbrevo/brevo-cli（Command-line tool to create, manage, and test Bre…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/getbrevo/brevo-cli) |
| Chargebee | — | 待核实 | 官方 GitHub 组织仓库 chargebee/cli（A command-line tool for building with Chargebee）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/chargebee/cli) |
| Mailgun | — | 待核实 | 官方 GitHub 组织仓库 mailgun/mailgun-mcp-server、mailgun/mailjet-mcp-server、mailgun/mailgun-cli（Implementation of Model Context Protocol server f…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/mailgun/mailgun-mcp-server) |
| Paddle | — | 待核实 | 官方 GitHub 组织仓库 PaddleHQ/paddle-mcp-server、PaddleHQ/paddle-cli、PaddleHQ/paddle-remote-mcp-instructions（Deprecated local MCP server for the Paddle API. U…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/PaddleHQ/paddle-mcp-server) |
| PayPal | — | 待核实 | MCP Registry 官方命名空间 com.paypal.mcp/mcp、io.github.paypal/paypal-mcp-server（PayPal MCP server provides access to PayPal services and operations f…）；官方 GitHub 组织仓库 paypal/paypal-mcp-server、paypal/developer-cli；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/paypal/paypal-mcp-server) |
| Plaid | — | 待核实 | 官方 GitHub 组织仓库 plaid/homebrew-plaid-cli；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/plaid/homebrew-plaid-cli) |
| Razorpay | — | 待核实 | 官方 GitHub 组织仓库 razorpay/razorpay-mcp-server、razorpay/razorpay-cli、razorpay/homebrew-razorpay-cli、razorpay/scoop-razorpay-cli（Razorpay's Official MCP Server）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/razorpay/razorpay-mcp-server) |
| Resend | — | 待核实 | 官方 GitHub 组织仓库 resend/resend-mcp、resend/resend-cli、resend/homebrew-cli（The official MCP server to send emails and intera…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/resend/resend-mcp) |
| Vonage | — | 待核实 | MCP Registry 官方命名空间 io.github.Vonage/vonage-documentation-mcp（MCP server for Vonage API documentation, code snippets, tutorials, an…）；官方 GitHub 组织仓库 Vonage/vonage-cli、Vonage/cloud-runtime-cli、Vonage/vonage-cli-code-snippets、Vonage/vonage-mcp-server-documentation（Vonage CLI tool.）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/Vonage/vonage-mcp-server-documentation) |

### 数据与监控

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Amplitude | — | 待核实 | 官方 GitHub 组织仓库 amplitude/mcp-marketplace、amplitude/mcp-server-guide、amplitude/Amplitude-MCP-Analytics-Node、amplitude/Amplitude-MCP-Analytics-Python（Amplitude's MCP plugins and their related agents,…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/amplitude/mcp-marketplace) |
| ClickHouse | — | 待核实 | MCP Registry 官方命名空间 io.github.ClickHouse/loom、io.github.ClickHouse/mcp-clickhouse（Shared long-term memory, document search and a code index for AI agen…）；官方 GitHub 组织仓库 ClickHouse/mcp-clickhouse（Connect ClickHouse to your AI assistants.）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://loom.clickhouse.com/docs/) |
| CockroachDB | — | 待核实 | 官方 GitHub 组织仓库 cockroachdb/cockroachdb-mcp-server（Model Context Protocol (MCP) server for Cockroach…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/cockroachdb/cockroachdb-mcp-server) |
| Confluent | — | 待核实 | 官方 GitHub 组织仓库 confluentinc/mcp-confluent、confluentinc/cli、confluentinc/cli-plugins、confluentinc/mcp-openapi-proxy；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/confluentinc/mcp-confluent) |
| Databricks | — | 待核实 | 官方 GitHub 组织仓库 databricks/cli、databricks/databricks-sql-cli、databricks/genie-code-cli（Databricks CLI）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/databricks/cli) |
| Dynatrace | — | 待核实 | MCP Registry 官方命名空间 io.github.Dynatrace/dynatrace-for-ai（Connect AI assistants to Dynatrace to query observability data and an…）；官方 GitHub 组织仓库 Dynatrace/dt-app-mcp-knowledge-base（Knowledge Base for dt-app-mcp）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://docs.dynatrace.com/docs/shortlink/dynatrace-mcp-server) |
| Grafana | — | 待核实 | 官方 GitHub 组织仓库 grafana/mcp-grafana、grafana/assistant-cli、grafana/mcp-k6、grafana/xk6-mcp（MCP server for Grafana）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/grafana/mcp-grafana) |
| Honeycomb | — | 待核实 | 官方 GitHub 组织仓库 honeycombio/honeycomb-mcp-in-ide-onboarding；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/honeycombio/honeycomb-mcp-in-ide-onboarding) |
| InfluxData | — | 待核实 | MCP Registry 官方命名空间 io.github.influxdata/influxdb3-mcp-server（Official InfluxDB 3 MCP server: query, write and manage Core, Enterpr…）；官方 GitHub 组织仓库 influxdata/influx-cli、influxdata/influxdb3_mcp_server（CLI for managing resources in InfluxDB v2）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/influxdata/influxdb3_mcp_server) |
| Metabase | — | 待核实 | MCP Registry 官方命名空间 io.github.metabase/mcp（Lets AI clients search, explore, query, and visualize data in a Metab…）；官方 GitHub 组织仓库 metabase/metabase-cli（`mb` is a command-line client for Metabase）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://www.metabase.com) |
| New Relic | — | 待核实 | 官方 GitHub 组织仓库 newrelic/newrelic-cli、newrelic/newrelic-lambda-cli、newrelic/newrelic-diagnostics-cli、newrelic/mcp-server（The New Relic Command Line Interface）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/newrelic/newrelic-cli) |
| Redis | — | 待核实 | MCP Registry 官方命名空间 io.github.redis/mcp-redis（Natural language interface designed for agentic applications to manag…）；官方 GitHub 组织仓库 redis/mcp-redis、redis/mcp-redis-cloud、redis/redis-mcp-java（The official Redis MCP Server is a natural langua…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/redis/mcp-redis) |
| Snowflake | — | 待核实 | MCP Registry 官方命名空间 io.github.Snowflake-Labs/mcp（MCP Server for Snowflake from Snowflake Labs）；官方 GitHub 组织仓库 snowflakedb/snowflake-cli、Snowflake-Labs/MCP-HOL-BUILD-2025、snowflakedb/snowflake-cli-templates、Snowflake-Labs/sfguide-mcp-cortex-agents（Snowflake CLI is an open-source command-line tool…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/Snowflake-Labs/mcp) |
| Splunk | — | 待核实 | 官方 GitHub 组织仓库 splunk/acs-cli、splunk/ai_agent_splunk_mcp_langgraph（Admin Config Service CLI）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/splunk/acs-cli) |
| TigerData（Timescale） | — | 待核实 | MCP Registry 官方命名空间 io.github.timescale/pg-aiguide、io.github.timescale/tiger-cli、io.github.timescale/tiger-skills（Comprehensive PostgreSQL documentation and best practices, including…）；官方 GitHub 组织仓库 timescale/tiger-cli、timescale/tiger-linear-mcp-server、timescale/tiger-gh-mcp-server、timescale/tiger-memory-mcp-server（Tiger CLI is the command-line interface for Tiger…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/timescale/pg-aiguide) |
| Upstash | — | 待核实 | MCP Registry 官方命名空间 io.github.upstash/context7、io.github.upstash/mcp-server、io.github.upstash/redis-mcp（Up-to-date docs for AI agents）；官方 GitHub 组织仓库 upstash/mcp-server、upstash/cli、upstash/qstash-cli、upstash/react-redis-cli（Upstash Model Context Server）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://context7.com) |

### 内容与电商

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Ghost | — | 待核实 | 官方 GitHub 组织仓库 TryGhost/Ghost-CLI（CLI Tool for installing & updating Ghost）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/TryGhost/Ghost-CLI) |
| Klaviyo | — | 待核实 | 官方 GitHub 组织仓库 klaviyo/klaviyo-cli（Klaviyo CLI — manage Klaviyo from the command line）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/klaviyo/klaviyo-cli) |
| Mailchimp | — | 待核实 | 官方 GitHub 组织仓库 mailchimp/mailchimp-marketing-cli（Work with the Mailchimp Marketing API from your t…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/mailchimp/mailchimp-marketing-cli) |
| Shopware | — | 待核实 | 官方 GitHub 组织仓库 shopware/shopware-cli、shopware/sw-sync-cli、shopware/shopware-mcp-evals、shopware/shopware-mcp-feedback（CLI for Shopware Account and Shopware 6）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/shopware/shopware-cli) |
| WooCommerce | — | 待核实 | 官方 GitHub 组织仓库 woocommerce/wc-mcp-ability（WooCommerce MCP and Ability Integration Demo Plug…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/woocommerce/wc-mcp-ability) |
| eBay | — | 待核实 | 官方 GitHub 组织仓库 eBay/npm-public-api-mcp；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/eBay/npm-public-api-mcp) |

### 硬件与 IoT

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Aqara | — | 待核实 | 官方 GitHub 组织仓库 aqara/aqara-mcp-server（Aqara's official MCP Server）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/aqara/aqara-mcp-server) |
| Espressif | — | 待核实 | 官方 GitHub 组织仓库 espressif/esp-rainmaker-mcp、espressif/esp-rainmaker-cli、espressif/esp-rainmaker-admin-cli（ESP RainMaker MCP server）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/espressif/esp-rainmaker-mcp) |

### 媒体与直播

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Agora | — | 待核实 | 官方 GitHub 组织仓库 AgoraIO/cli（Official Agora CLI, Click below to check out the…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/AgoraIO/cli) |
| LiveKit | — | 待核实 | 官方 GitHub 组织仓库 livekit/livekit-cli（Command line interface to LiveKit）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/livekit/livekit-cli) |
| Reddit | — | 待核实 | 官方 GitHub 组织仓库 reddit/suitereact-mcp、reddit/devvit-mcp（MCP server, agent skills, and a React framework f…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/reddit/suitereact-mcp) |

### 存储与文件

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| Backblaze B2 | — | 待核实 | 官方 GitHub 组织仓库 Backblaze/B2_Command_Line_Tool（The command-line tool that gives easy access to a…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/Backblaze/B2_Command_Line_Tool) |
| MEGA | — | 待核实 | 官方 GitHub 组织仓库 meganz/MEGAcmd、meganz/mega-mcp（Command Line Interactive and Scriptable Applicati…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/meganz/MEGAcmd) |
| ownCloud | — | 待核实 | 官方 GitHub 组织仓库 owncloud/ocis-mcp-server（MCP server exposing ownCloud Infinite Scale (oCIS…）；待核实官方入口后补全 CLI/MCP 条目 | [文档](https://github.com/owncloud/ocis-mcp-server) |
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
