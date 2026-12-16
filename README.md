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
- 已核实条目：**160**（其中同时提供官方 MCP 的：97）
- 其中官方 CLI：**157**｜社区实现：**2**｜待核实：**1**
- 待排查候选：**1**（待核实线索 0，仅 API 1；附文档链接 1 条）
- 最后更新：2026-12-16
<!-- STATS:END -->

## 登记表

<!-- INDEX:BEGIN -->
| 平台 | 口子 | 命令 | 类别 | 厂商 | 状态 | 说明 | 来源 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Airtable | CLI+MCP | `airtable-mcp` | 办公协作 | Airtable | 官方 | Airtable 官方 MCP CLI 与托管 MCP server，可在终端或 Agent 中调用 Airtable MCP 工具读写 base 与记录。 | [文档](https://github.com/Airtable/airtable-mcp-cli) · [MCP](https://mcp.airtable.com/mcp) |
| Intercom | MCP | `npx mcp-remote https://mcp.intercom.com/mcp` | 办公协作 | Intercom | 官方 | Intercom 官方托管 MCP server，提供 6 个工具让 AI 读取与搜索 Intercom 对话数据。 | [文档](https://github.com/intercom/intercom-mcp-server) · [MCP](https://mcp.intercom.com/mcp) |
| Monday.com Apps CLI | CLI | `mapps` | 办公协作 | Monday.com | 官方 | monday.com 官方 CLI（mapps），用于 monday-code 生态下的应用开发、构建与部署管理。 | [文档](https://github.com/mondaycom/monday-apps-cli) |
| Monday.com（MCP） | MCP | `npx @mondaydotcomorg/monday-api-mcp` | 办公协作 | Monday.com | 官方 | monday.com 官方 MCP server，提供托管与本地两种方式让 AI Agent 访问工作区数据与工具。 | [文档](https://github.com/mondaycom/mcp) · [MCP](https://mcp.monday.com/mcp) |
| Slack | CLI | `slack` | 办公协作 | Salesforce | 官方 | 官方 CLI，用于创建、运行、部署 Slack App，管理 triggers 与 datastore。 | [文档](https://docs.slack.dev/tools/slack-cli/) |
| Zoom | CLI+MCP | `zoom` | 办公协作 | Zoom | 官方 | Zoom 官方 Blueprint CLI（zoom）用于模板化创建和运行 Zoom Workplace 应用，并官方托管多套远程 MCP server（meeting/chat/tasks/admin 等）。 | [文档](https://github.com/zoom/zoom-blueprint-cli) · [MCP](https://github.com/zoom/mcp-registry) |
| 企业微信 | CLI | `wecom-cli` | 办公协作 | 腾讯 | 官方 | 官方开源（Rust 实现），覆盖消息、邮件、文档、待办、日程、会议、微盘、通讯录等业务能力。 | [文档](https://open.work.weixin.qq.com/help2/pc/21676) · [仓库](https://github.com/WecomTeam/wecom-cli) |
| 钉钉 | CLI | `dws` | 办公协作 | 阿里巴巴 | 官方 | DingTalk Workspace CLI，官方开源，覆盖 13 个产品共 159 条命令，含 Raw API 直连与服务端 Token 自动管理。 | [文档](https://open.dingtalk.com/dingtalk-cli) · [仓库](https://github.com/DingTalk-Real-AI/dingtalk-workspace-cli) |
| 飞书 / Lark | CLI | `lark-cli` | 办公协作 | 字节跳动 | 官方 | 官方开源的 Agent-Native CLI，覆盖消息、文档、多维表格、表格、日历、邮件、任务、会议等 200+ 命令。 | [文档](https://open.feishu.cn/document/mcp_open_tools/feishu-cli-let-ai-actually-do-your-work-in-feishu) · [仓库](https://github.com/larksuite/cli) |
| Notion | CLI | `notion` | 办公协作 | Notion | 待核实 | 有报道称 Notion 2026 年推出 Developer Platform 并包含 CLI，但尚未从官方文档确认命令名与安装方式。 | [文档](https://developers.notion.com/) |
| Asana | CLI+MCP | `asana-cli` | 研发管理 | Asana | 官方 | Asana 官方 CLI，用于从终端或脚本读写 Asana API 数据，并面向 AI Agent 场景。 | [文档](https://developers.asana.com/docs/asana-cli) · [MCP](https://developers.asana.com/docs/mcp-server) |
| Atlassian（Jira / Confluence） | CLI | `acli` | 研发管理 | Atlassian | 官方 | Atlassian 官方 CLI，在终端里操作组织与产品，目前以 Jira 能力为主。 | [文档](https://developer.atlassian.com/cloud/acli/guides/introduction/) |
| Buildkite | CLI+MCP | `bk` | 研发管理 | Buildkite | 官方 | Buildkite 官方 CLI（bk）用于管理流水线、构建与认证，同时提供官方 MCP server（stdio 与托管）查询构建与测试数据。 | [文档](https://github.com/buildkite/cli) · [MCP](https://buildkite.com/docs/apis/mcp-server) |
| CircleCI | CLI+MCP | `circleci` | 研发管理 | CircleCI | 官方 | CircleCI 官方 CLI（agent-friendly）管理 CI 运行与作业，并官方提供托管 MCP 与 CLI MCP（旧 npx 本地 MCP 已弃用）。 | [文档](https://cli.circleci.com) · [仓库](https://github.com/CircleCI-Public/circleci-cli) · [MCP](https://circleci.com/docs/guides/toolkit/circleci-mcp-overview/) |
| GitHub | CLI | `gh` | 研发管理 | GitHub | 官方 | GitHub 官方命令行工具，可在终端处理 issue、PR、workflow、release 与 API。 | [文档](https://cli.github.com/manual/) · [仓库](https://github.com/cli/cli) |
| GitLab | CLI | `glab` | 研发管理 | GitLab | 官方 | GitLab 官方 CLI，支持 issue、MR、CI/CD、release、容器仓库等操作。 | [文档](https://docs.gitlab.com/cli/) · [仓库](https://gitlab.com/gitlab-org/cli) |
| Gitee（企业版 MCP Server） | MCP | `mcp-gitee-ent` | 研发管理 | Gitee | 官方 | Gitee 企业版官方 MCP Server（mcp-gitee-ent），覆盖企业信息、任务管理、项目管理、PR 操作与代码评审等场景；未见官方 CLI。 | [文档](https://help.gitee.com/enterprise/ai/mcp-server) · [仓库](https://gitee.com/oschina/mcp-gitee-ent) · [MCP](https://help.gitee.com/enterprise/ai/mcp-server) |
| Google Apps Script | CLI | `clasp` | 研发管理 | Google | 官方 | 在终端开发和管理 Google Apps Script 项目的官方开源 CLI，支持本地开发、push/pull、版本与部署。 | [文档](https://developers.google.com/apps-script/guides/clasp) · [仓库](https://github.com/google/clasp) |
| JFrog | CLI+MCP | `jfrog` | 研发管理 | JFrog | 官方 | JFrog 官方 CLI（jfrog）自动化 Artifactory/Xray 等平台操作，并官方提供 Remote MCP Server（SaaS GA，OAuth 接入）。 | [文档](https://jfrog.com/getcli/) · [仓库](https://github.com/jfrog/jfrog-cli) · [MCP](https://github.com/jfrog/jfrog-mcp-server) |
| LaunchDarkly | MCP | `npx --package @launchdarkly/mcp-server -- mcp start` | 研发管理 | LaunchDarkly | 官方 | LaunchDarkly 官方 MCP server（托管与自托管本地版），供 AI 助手查询与管理 feature flag 等数据。 | [文档](https://launchdarkly.com/docs/home/getting-started/mcp-hosted) · [仓库](https://github.com/launchdarkly/mcp-server) · [MCP](https://launchdarkly.com/docs/home/getting-started/mcp-hosted) |
| Postman | CLI | `newman` | 研发管理 | Postman | 官方 | Postman 官方命令行 collection runner，可在 CI/CD 中运行测试 Postman 集合。 | [文档](https://github.com/postmanlabs/newman) |
| SonarQube / SonarSource | MCP | `docker run -i --rm -e SONARQUBE_TOKEN sonarsource/sonarqube-mcp` | 研发管理 | SonarSource | 官方 | SonarSource 官方 SonarQube MCP Server，让 AI Agent 直接调用 SonarQube Cloud/Server 做代码质量与安全分析。 | [文档](https://www.sonarsource.com/products/sonarqube/mcp-server/) · [仓库](https://github.com/SonarSource/sonarqube-mcp-server) · [MCP](https://www.sonarsource.com/products/sonarqube/mcp-server/) |
| Sourcegraph | CLI+MCP | `src` | 研发管理 | Sourcegraph | 官方 | Sourcegraph 官方 CLI（src）调用 GraphQL API 与搜索/批量操作，同时提供 Sourcegraph MCP Server 让 Agent 访问代码搜索与代码智能能力。 | [文档](https://sourcegraph.com/docs/cli) · [仓库](https://github.com/sourcegraph/src-cli) · [MCP](https://sourcegraph.com/docs/api/mcp) |
| Linear | CLI | `linear` | 研发管理 | Linear | 社区 | 无官方 CLI；社区实现较活跃，如 schpet/linear-cli、linearis，均面向 AI Agent 场景输出 JSON。 | [文档](https://github.com/schpet/linear-cli) |
| Canva | CLI+MCP | `canva` | 建站与设计 | Canva | 官方 | Canva 官方开发者 CLI（canva）用于创建与管理 Canva 应用及预览，另有官方 Canva Dev MCP server 让 AI Agent 创建与编辑设计。 | [文档](https://www.canva.dev/docs/apps/canva-cli/) · [MCP](https://www.canva.dev/docs/apps/mcp/) |
| Figma（Code Connect） | CLI+MCP | `figma connect` | 建站与设计 | Figma | 官方 | 官方 Code Connect CLI，用于连接、发布、取消发布设计组件与代码组件的映射；另有官方 Dev Mode MCP server。 | [文档](https://developers.figma.com/docs/code-connect/quickstart-guide/) · [MCP](https://www.figma.com/blog/introducing-figma-mcp-server/) |
| Miro | MCP | `npx mcp-remote https://mcp.miro.com/` | 建站与设计 | Miro | 官方 | Miro 官方 MCP Server，让 AI Agent 读取并创建 Miro 白板中的图表、文档、表格与便签等内容。 | [文档](https://developers.miro.com/docs/mcp-intro) · [仓库](https://github.com/miroapp/miro-ai) · [MCP](https://mcp.miro.com/) |
| Retool | CLI | `retool` | 建站与设计 | Retool | 官方 | Retool 官方开源 CLI，用于在终端管理 classic apps、workflows 等 Retool 功能。 | [文档](https://github.com/tryretool/retool-cli) |
| Sketch | MCP | `见官方文档（Sketch 应用内启用 MCP Server）` | 建站与设计 | Sketch | 官方 | Sketch 官方 MCP Server，让 AI 客户端直接与运行中的 Sketch 应用交互并读写设计稿。 | [文档](https://www.sketch.com/docs/mcp-server/) · [仓库](https://github.com/sketch-hq/sketch-mcp-bundle) · [MCP](https://www.sketch.com/docs/mcp-server/) |
| Webflow | CLI | `webflow` | 建站与设计 | Webflow | 官方 | 官方 CLI，管理 sites / CMS / assets / Webflow Cloud，devlink 可把设计组件导出为本地 React 代码。 | [文档](https://developers.webflow.com/cli/reference/webflow-cli) |
| WordPress.com / Automattic | MCP | `npx @automattic/mcp-wordpress-remote` | 建站与设计 | Automattic | 官方 | Automattic 官方开源 stdio-to-HTTP 代理，让仅支持 stdio 的 MCP 客户端连接 WordPress MCP servers（OAuth/JWT/应用密码）。 | [文档](https://github.com/Automattic/mcp-wordpress-remote) · [MCP](https://github.com/Automattic/mcp-wordpress-remote) |
| 微信小程序 | CLI | `miniprogram-ci` | 建站与设计 | 腾讯微信 | 官方 | 从微信开发者工具抽离的官方编译模块，可通过命令行或 Node 脚本上传、预览小程序代码与构建 npm。 | [文档](https://developers.weixin.qq.com/miniprogram/dev/devtools/ci.html) |
| 支付宝小程序 | CLI | `minidev` | 建站与设计 | 支付宝 / 蚂蚁集团 | 官方 | 支付宝小程序官方开发 CLI（minidev），支持创建项目、本地构建、真机预览/调试、上传提审及 Node.js API 调用。 | [文档](https://opendoc.alipay.com/mini/02q17j?pathHash=c8856bdf) |
| AWS CLI | CLI+MCP | `aws` | 云与基础设施 | Amazon Web Services | 官方 | AWS 官方命令行工具，用于在本地终端管理 AWS 服务与资源，覆盖全量 AWS 服务。 | [文档](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) · [仓库](https://github.com/aws/aws-cli) · [MCP](https://awslabs.github.io/mcp/) |
| Akamai | CLI | `akamai` | 云与基础设施 | Akamai | 官方 | Akamai 官方 CLI，通过产品子命令在终端配置 Akamai 平台与各项产品（CDN、缓存清理、属性管理等）。 | [文档](https://techdocs.akamai.com/developer/docs/about-clis) · [仓库](https://github.com/akamai/cli) |
| Azure | CLI+MCP | `az` | 云与基础设施 | Microsoft | 官方 | Azure 官方跨平台 CLI，可在 Windows、Linux、macOS 及 Docker/Cloud Shell 中管理 Azure。 | [文档](https://learn.microsoft.com/cli/azure/install-azure-cli) · [MCP](https://learn.microsoft.com/azure/developer/azure-mcp-server/overview) |
| Cloudflare Workers | CLI+MCP | `wrangler` | 云与基础设施 | Cloudflare | 官方 | Cloudflare 官方 CLI，用于构建、开发、测试和部署 Workers / Pages 等项目。 | [文档](https://developers.cloudflare.com/workers/wrangler/install-and-update/) · [仓库](https://github.com/cloudflare/workers-sdk/tree/main/packages/wrangler) · [MCP](https://github.com/cloudflare/mcp-server-cloudflare) |
| Deno | CLI | `deno` | 云与基础设施 | Deno Land | 官方 | Deno 官方运行时 CLI，包含 deno deploy 子命令用于 Deno Deploy 部署与管理。 | [文档](https://docs.deno.com/runtime/reference/cli/) · [仓库](https://github.com/denoland/deno) |
| DigitalOcean | CLI | `doctl` | 云与基础设施 | DigitalOcean | 官方 | DigitalOcean 官方 CLI（doctl），覆盖账户、Droplet、App Platform、数据库、网络等 API 操作。 | [文档](https://docs.digitalocean.com/reference/doctl/) · [仓库](https://github.com/digitalocean/doctl) |
| Docker | CLI+MCP | `docker` | 云与基础设施 | Docker | 官方 | Docker 官方 CLI（docker）管理容器、镜像与构建，并通过官方 MCP Toolkit / MCP Gateway 向 AI Agent 暴露 MCP 工具与目录。 | [文档](https://docs.docker.com/reference/cli/docker/) · [仓库](https://github.com/docker/cli) · [MCP](https://docs.docker.com/ai/mcp-catalog-and-toolkit/) |
| Fastly | CLI+MCP | `fastly` | 云与基础设施 | Fastly | 官方 | Fastly 官方 CLI（fastly）构建、部署与配置 Fastly 服务，另有官方开源 Fastly MCP Server 让 AI 管理 CDN 与 Compute 资源。 | [文档](https://www.fastly.com/documentation/reference/tools/cli) · [仓库](https://github.com/fastly/cli) · [MCP](https://github.com/fastly/mcp) |
| Fly.io | CLI+MCP | `flyctl` | 云与基础设施 | Fly.io | 官方 | Fly.io 官方 CLI，用于创建账号、部署和管理应用、托管 Postgres 等资源。 | [文档](https://fly.io/docs/flyctl/install/) · [MCP](https://mcp.fly.io/guide.md) |
| Google Cloud | CLI+MCP | `gcloud` | 云与基础设施 | Google | 官方 | Google Cloud 官方 CLI，用于管理 Google Cloud 资源、初始化配置及运行 gcloud 命令；另含 gsutil / bq 等子工具。 | [文档](https://cloud.google.com/sdk/docs/install) · [MCP](https://docs.cloud.google.com/mcp/overview) |
| HashiCorp Terraform | CLI+MCP | `terraform` | 云与基础设施 | HashiCorp | 官方 | HashiCorp 官方 Terraform CLI，并官方提供 Terraform MCP Server 支持 IaC 开发、Provider/模块检索与 HCP Terraform 自动化。 | [文档](https://developer.hashicorp.com/terraform/cli) · [仓库](https://github.com/hashicorp/terraform) · [MCP](https://github.com/hashicorp/terraform-mcp-server) |
| Heroku | CLI+MCP | `heroku` | 云与基础设施 | Salesforce / Heroku | 官方 | Heroku 官方 CLI（heroku）管理应用、发布与平台资源，并内置 heroku mcp 子命令以 stdio 模式启动 Heroku MCP server。 | [文档](https://devcenter.heroku.com/articles/heroku-cli) · [仓库](https://github.com/heroku/cli) · [MCP](https://github.com/heroku/cli/blob/main/docs/mcp.md) |
| Hetzner Cloud | CLI | `hcloud` | 云与基础设施 | Hetzner | 官方 | Hetzner 官方 CLI（hcloud），用于在终端管理 Hetzner Cloud 的项目、服务器、网络与存储等资源。 | [文档](https://docs.hetzner.cloud/) · [仓库](https://github.com/hetznercloud/cli) |
| IBM Cloud | CLI | `ibmcloud` | 云与基础设施 | IBM | 官方 | IBM Cloud 官方 CLI（ibmcloud），用于登录并管理 IBM Cloud 账户与各类云资源，支持插件扩展。 | [文档](https://cloud.ibm.com/docs/cli?topic=cli-getting-started) |
| Linode | CLI | `linode-cli` | 云与基础设施 | Akamai / Linode | 官方 | Linode 官方命令行工具（linode-cli），可访问 Linode API 全部端点并以表格或 JSON 输出结果。 | [文档](https://github.com/linode/linode-cli) |
| Neon | CLI+MCP | `neon` | 云与基础设施 | Neon | 官方 | Neon 官方终端工具，用于管理 Serverless Postgres 的项目、分支、数据库、角色与连接串。 | [文档](https://neon.com/docs/reference/neon-cli) · [仓库](https://github.com/neondatabase/neon-pkgs/tree/main/packages/cli) · [MCP](https://neon.com/docs/ai/neon-mcp-server) |
| Netlify | CLI+MCP | `netlify` | 云与基础设施 | Netlify | 官方 | Netlify 官方 CLI，支持本地开发、本地构建、站点部署及环境变量管理。 | [文档](https://docs.netlify.com/api-and-cli-guides/cli-guides/get-started-with-cli/) · [仓库](https://github.com/netlify/cli) · [MCP](https://docs.netlify.com/build/build-with-ai/agent-setup-overview/) |
| OVHcloud | CLI+MCP | `ovhcloud` | 云与基础设施 | OVHcloud | 官方 | OVHcloud 官方 CLI（ovhcloud）管理云资源与服务，并官方提供按 API 分区拆分的远程 MCP server（EU/CA/US 区域）。 | [文档](https://github.com/ovh/ovhcloud-cli) · [MCP](https://developers.eu.ovhcloud.com/ai/mcp/) |
| Oracle Cloud | CLI | `oci` | 云与基础设施 | Oracle | 官方 | Oracle Cloud Infrastructure 官方 CLI（oci），支持交互式补全与全量 OCI API 调用来管理云资源。 | [文档](https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/cliinstall.htm) · [仓库](https://github.com/oracle/oci-cli) |
| Railway | CLI+MCP | `railway` | 云与基础设施 | Railway | 官方 | Railway 官方 CLI，用于在命令行管理 Railway 项目、部署、服务、变量、日志及网络。 | [文档](https://docs.railway.com/guides/cli) · [仓库](https://github.com/railwayapp/cli) · [MCP](https://docs.railway.com/cli/mcp) |
| Render | CLI+MCP | `render` | 云与基础设施 | Render | 官方 | Render 官方 CLI，用于管理 Render 服务与数据存储、触发部署、查看日志及校验 Blueprint。 | [文档](https://render.com/docs/cli) · [仓库](https://github.com/render-oss/cli) · [MCP](https://render.com/docs/mcp-server) |
| Scaleway | CLI+MCP | `scw` | 云与基础设施 | Scaleway | 官方 | Scaleway 官方 CLI（scw）管理云资源并带交互式配置，同时提供官方 Scaleway MCP server。 | [文档](https://github.com/scaleway/scaleway-cli) · [MCP](https://cli.scaleway.com/) |
| Supabase | CLI+MCP | `supabase` | 云与基础设施 | Supabase | 官方 | Supabase 官方 CLI，用于本地运行 Supabase 栈、连接托管项目并配置 CI/CD 工作流。 | [文档](https://supabase.com/docs/guides/local-development/cli/getting-started) · [仓库](https://github.com/supabase/cli) · [MCP](https://supabase.com/docs/guides/getting-started/mcp) |
| Turso | CLI+MCP | `turso` | 云与基础设施 | Turso | 官方 | Turso 官方 CLI，用于管理 libSQL 数据库、API Token、组织及启动数据库 shell。 | [文档](https://docs.turso.tech/cli/installation) · [仓库](https://github.com/tursodatabase/turso-cli) · [MCP](https://docs.turso.tech/integrations/mcp) |
| UCloud | CLI | `ucloud` | 云与基础设施 | UCloud（优刻得） | 官方 | UCloud CLI 基于 ucloud-sdk-go 调用 OpenAPI，为管理 UCloud 平台资源和服务提供一致的操作接口。 | [文档](https://docs.ucloud.cn/cli/intro) · [仓库](https://github.com/ucloud/ucloud-cli) |
| Vercel | CLI+MCP | `vercel` | 云与基础设施 | Vercel | 官方 | Vercel 官方 CLI，可在终端管理项目、部署、日志、域名、DNS、证书与环境变量。 | [文档](https://vercel.com/docs/cli) · [MCP](https://vercel.com/docs/cli/mcp) |
| Vultr | CLI+MCP | `vultr-cli` | 云与基础设施 | Vultr | 官方 | Vultr 官方命令行工具（vultr-cli）管理账户、实例、裸金属、存储与网络，并官方托管 Vultr MCP Server（Public Beta）。 | [文档](https://github.com/vultr/vultr-cli) · [MCP](https://github.com/vultr/vultr-mcp) |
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
| AssemblyAI | CLI+MCP | `assembly` | AI 与模型 | AssemblyAI | 官方 | AssemblyAI 官方 CLI（assembly）转写音频并提供环境诊断，另官方托管远程 MCP server（https://mcp.assemblyai.com/mcp）供 AI 调用转录能力。 | [文档](https://github.com/AssemblyAI/cli) · [MCP](https://github.com/AssemblyAI/assemblyai-mcp) |
| Codex | CLI | `codex` | AI 与模型 | OpenAI | 官方 | 官方开源编码代理 CLI，在终端里读改代码、执行命令、跑可复现的自动化任务。 | [文档](https://github.com/openai/codex) |
| Cohere | CLI+MCP | `co` | AI 与模型 | Cohere | 官方 | Cohere 官方平台 CLI（命令名 co），用于登录、管理 API Key 和运行 finetune。 | [文档](https://docs.cohere.com/reference/command) · [MCP](https://docs.cohere.com/_mcp/server) |
| Deepgram | CLI+MCP | `dg` | AI 与模型 | Deepgram | 官方 | Deepgram 官方 CLI（dg / deepgram）支持登录、语音转写、TTS 与密钥管理，另官方开源 deepgram-mcp（工具列表运行时从 API 拉取）。 | [文档](https://github.com/deepgram/cli) · [MCP](https://github.com/deepgram/mcp) |
| ElevenLabs | CLI+MCP | `elevenlabs` | AI 与模型 | ElevenLabs | 官方 | ElevenLabs 官方 CLI 覆盖全量 API 与 Agents as Code 配置同步，另官方提供托管 MCP server（原本地 elevenlabs-mcp 已归档并弃用）。 | [文档](https://github.com/elevenlabs/cli) · [MCP](https://elevenlabs.io/docs/eleven-agents/operate/hosted-mcp) |
| Gemini CLI | CLI | `gemini` | AI 与模型 | Google | 官方 | Google 官方开源终端 AI 编码代理，可读写代码、执行任务并接入 MCP 工具。 | [文档](https://geminicli.com/docs/get-started/installation) · [仓库](https://github.com/google-gemini/gemini-cli) |
| GitHub Copilot CLI | CLI+MCP | `copilot` | AI 与模型 | GitHub | 官方 | GitHub 官方终端 Copilot 编码代理，支持交互/程序化使用并默认集成 GitHub MCP。 | [文档](https://docs.github.com/copilot/concepts/agents/about-copilot-cli) · [仓库](https://github.com/github/copilot-cli) · [MCP](https://github.com/github/github-mcp-server) |
| Groq | MCP | `npx groq-compound-mcp-server` | AI 与模型 | Groq | 官方 | Groq 官方开源 Compound MCP Server，将 Groq 推理与搜索、代码执行等工具暴露给 MCP 客户端；另有官方 groq-mcp-server。 | [文档](https://github.com/groq/compound-mcp-server) · [MCP](https://github.com/groq/compound-mcp-server) |
| Hugging Face | CLI+MCP | `hf` | AI 与模型 | Hugging Face | 官方 | Hugging Face 官方 Hub 命令行工具，用于登录、管理仓库、上传下载模型/数据集及 Spaces。 | [文档](https://huggingface.co/docs/huggingface_hub/guides/cli) · [仓库](https://github.com/huggingface/huggingface_hub) · [MCP](https://huggingface.co/mcp) |
| Kimi Code | CLI | `kimi` | AI 与模型 | 月之暗面 Moonshot AI | 官方 | 官方开源终端编码代理，可读写代码、执行 shell、抓取网页，也支持 ACP 编辑器集成。 | [文档](https://github.com/MoonshotAI/kimi-code) |
| LM Studio | CLI | `lms` | AI 与模型 | LM Studio | 官方 | LM Studio 官方随桌面应用附带的 lms 命令行工具，用于管理本地模型、服务、运行时与 LM Link。 | [文档](https://lmstudio.ai/docs/cli) · [仓库](https://github.com/lmstudio-ai/lms) |
| MiniMax | CLI+MCP | `mmx` | AI 与模型 | MiniMax | 官方 | MiniMax 官方 CLI（mmx）支持 OAuth/API key 登录与语音、文本等能力，另官方提供 MiniMax-MCP（Python）与 MiniMax-MCP-JS。 | [文档](https://github.com/MiniMax-AI/cli) · [MCP](https://github.com/MiniMax-AI/MiniMax-MCP) |
| Mistral AI | CLI | `mistral` | AI 与模型 | Mistral AI | 官方 | Mistral AI 官方命令行工具（mistral），用于应用脚手架、开发部署等流程，并支持 API key 或登录认证。 | [文档](https://github.com/mistralai/cli) |
| ModelScope（魔搭社区） | MCP | `uvx modelscope-mcp-server` | AI 与模型 | 阿里巴巴 / ModelScope | 官方 | ModelScope（魔搭社区）官方 MCP Server，可检索模型、数据集、创空间、论文与 MCP 资源。 | [文档](https://github.com/modelscope/modelscope-mcp-server) · [MCP](https://github.com/modelscope/modelscope-mcp-server) |
| Ollama | CLI | `ollama` | AI 与模型 | Ollama | 官方 | Ollama 官方本地/云端模型 CLI，可运行模型、下载管理模型并启动编码代理集成。 | [文档](https://docs.ollama.com/cli) · [仓库](https://github.com/ollama/ollama) |
| OpenAI API | CLI | `openai` | AI 与模型 | OpenAI | 官方 | 官方 API 命令行工具，覆盖 Responses、结构化输出、图像、语音等接口调用。 | [文档](https://developers.openai.com/api/docs/libraries/openai-cli) |
| Perplexity | CLI+MCP | `pplx` | AI 与模型 | Perplexity | 官方 | Perplexity 官方 CLI（pplx）支持搜索、对话与 JSON 输出，另官方提供 API MCP Server（托管 https://api.perplexity.ai/mcp 与本地开源实现）。 | [文档](https://github.com/perplexityai/perplexity-cli) · [MCP](https://docs.perplexity.ai/docs/getting-started/integrations/mcp-server) |
| Qwen Code | CLI | `qwen` | AI 与模型 | 阿里巴巴（Qwen） | 官方 | Qwen 官方开源终端 AI 编码代理，支持多种模型协议并扩展到桌面/Web/IM。 | [文档](https://qwenlm.github.io/qwen-code-docs/en/users/overview) · [仓库](https://github.com/QwenLM/qwen-code) |
| Replicate | CLI+MCP | `replicate` | AI 与模型 | Replicate | 官方 | Replicate 官方命令行工具，用于运行模型预测、训练及管理模型与硬件。 | [文档](https://github.com/replicate/cli) · [MCP](https://replicate.com/docs/reference/mcp) |
| SiliconFlow（硅基流动） | CLI | `siliconcloud` | AI 与模型 | SiliconFlow | 官方 | SiliconFlow（硅基流动）官方命令行工具 siliconcloud，用于登录并管理 Silicon Cloud 上的文件；另有 BizyAir CLI（bizyair）管理 BizyAir 模型文件。 | [文档](https://github.com/siliconflow/siliconcloud-cli) |
| Z.ai / GLM | CLI+MCP | `coding-helper` | AI 与模型 | Z.ai（智谱 GLM） | 官方 | 智谱 GLM Coding Plan 官方配置助手 CLI（coding-helper / chelper），并官方提供 Vision / Web Reader / Web Search / Zread 等 MCP server。 | [文档](https://docs.z.ai/devpack/extension/coding-tool-helper) · [MCP](https://docs.z.ai/devpack/mcp/vision-mcp-server) |
| 火山方舟（豆包） Ark CLI | CLI | `arkcli` | AI 与模型 | 字节跳动 / 火山引擎 | 官方 | 火山方舟平台官方命令行工具，支持模型调用、图片/视频生成、多模态理解、Endpoint 部署、精调、用量账单查询与 Coding Plan / Agent 配置。 | [文档](https://github.com/volcengine/ark-cli) |
| Adyen | MCP | `npx @adyen/mcp` | 支付与短信 | Adyen | 官方 | Adyen 官方 MCP server（alpha），让 LLM 通过工具调用 Checkout / Management API（支付链接、退款、终端与 webhook 管理等）；未见通用操作型 CLI。 | [文档](https://docs.adyen.com/development-resources/mcp-server/) · [仓库](https://github.com/Adyen/adyen-mcp) · [MCP](https://docs.adyen.com/development-resources/mcp-server/) |
| Brevo | CLI | `brevo` | 支付与短信 | Brevo（原 Sendinblue） | 官方 | Brevo 官方 CLI（brevo）用于在终端构建 Brevo 集成、OAuth/UI 应用与 Brevo Functions 脚手架。 | [文档](https://developers.brevo.com/docs/cli-reference) · [仓库](https://github.com/getbrevo/brevo-cli) |
| Chargebee | CLI | `chargebee` | 支付与短信 | Chargebee | 官方 | Chargebee 官方 CLI（chargebee，别名 cb）用于管理订阅计费资源、账户与自动化操作。 | [文档](https://www.chargebee.com/docs/cli) · [仓库](https://github.com/chargebee/cli) |
| Mailgun | CLI+MCP | `mailgun` | 支付与短信 | Mailgun（Sinch） | 官方 | Mailgun 官方开源 Mailgun MCP Server（本地 stdio）让 AI 操作邮件发送与账户数据，另提供早期预览版官方 CLI（mailgun）。 | [文档](https://github.com/mailgun/mailgun-mcp-server) · [MCP](https://github.com/mailgun/mailgun-mcp-server) |
| Paddle | CLI+MCP | `paddle` | 支付与短信 | Paddle | 官方 | Paddle 官方 CLI（paddle）面向 Paddle Billing API 提供资源命令与 Agent 友好 JSON 输出，另提供远程 MCP server（sandbox/live）。 | [文档](https://developer.paddle.com/sdks/ai/paddle-mcp) · [仓库](https://github.com/PaddleHQ/paddle-cli) · [MCP](https://developer.paddle.com/sdks/ai/paddle-mcp) |
| PayPal（MCP） | MCP | `npx -y @paypal/mcp --tools=all` | 支付与短信 | PayPal | 官方 | PayPal 官方开源 MCP Server，通过 PayPal Access Token 调用订单、支付等 API 工具（支持 Sandbox/Live）。 | [文档](https://github.com/paypal/paypal-mcp-server) · [MCP](https://github.com/paypal/paypal-mcp-server) |
| Plaid | CLI+MCP | `plaid` | 支付与短信 | Plaid | 官方 | Plaid 官方 CLI（plaid）在终端访问 Balance、Transactions、Investments、Liabilities 等 API 并支持 --json，另提供 Dashboard 远程 MCP 与本地 AI coding toolkit MCP。 | [文档](https://plaid.com/docs/resources/cli/) · [MCP](https://plaid.com/docs/resources/mcp/) |
| Razorpay | CLI+MCP | `razorpay` | 支付与短信 | Razorpay | 官方 | Razorpay 官方 CLI（razorpay）支持交互式配置并调用支付 API，另官方提供远程/本地 MCP Server（https://mcp.razorpay.com/mcp）。 | [文档](https://razorpay.com/docs/mcp-server/) · [仓库](https://github.com/razorpay/razorpay-mcp-server) · [MCP](https://mcp.razorpay.com/mcp) |
| Resend | CLI+MCP | `resend` | 支付与短信 | Resend | 官方 | Resend 官方 CLI（resend）发送邮件与管理资源，另官方提供托管远程 MCP（https://mcp.resend.com/mcp）与本地 stdio 包 resend-mcp。 | [文档](https://github.com/resend/resend-mcp) · [MCP](https://mcp.resend.com/mcp) |
| Square | CLI+MCP | `square` | 支付与短信 | Square | 官方 | Square 官方 CLI（Beta），为开发者与 AI Agent 提供公共 Square API 的命令行访问。 | [文档](https://developer.squareup.com/docs/cli) · [仓库](https://github.com/square/cli) · [MCP](https://developer.squareup.com/docs/mcp) |
| Stripe | CLI+MCP | `stripe` | 支付与短信 | Stripe | 官方 | Stripe 官方命令行工具，用于管理 Stripe 集成、测试 webhook、触发事件、查看 API 日志和操作 API 对象。 | [文档](https://docs.stripe.com/stripe-cli) · [仓库](https://github.com/stripe/stripe-cli) · [MCP](https://docs.stripe.com/mcp) |
| Twilio | CLI | `twilio` | 支付与短信 | Twilio | 官方 | Twilio 官方 CLI，可在终端管理 Twilio 资源、调用 API、处理电话号码与插件。 | [文档](https://www.twilio.com/docs/twilio-cli/quickstart) · [仓库](https://github.com/twilio/twilio-cli) |
| Vonage | CLI+MCP | `vonage` | 支付与短信 | Vonage | 官方 | Vonage 官方 CLI（vonage）管理应用、号码与消息等 API，另官方提供 Vonage Documentation MCP Server（仅检索官方文档/示例，不执行 API 操作）。 | [文档](https://github.com/Vonage/vonage-cli) · [MCP](https://github.com/Vonage/vonage-mcp-server-documentation) |
| Amplitude | MCP | `claude plugin install amplitude` | 数据与监控 | Amplitude | 官方 | Amplitude 官方 MCP 插件市场，支持在 Claude Code、Codex、Gemini CLI、Cursor 中安装 Amplitude MCP 以查询分析数据。 | [文档](https://github.com/amplitude/mcp-marketplace) · [MCP](https://github.com/amplitude/mcp-marketplace) |
| ClickHouse Loom | CLI+MCP | `loom` | 数据与监控 | ClickHouse | 官方 | ClickHouse 官方开源自托管 coding agent 共享记忆服务 Loom，含 loom CLI 与 /mcp 端点，可存记忆、代码索引、文档与决策记录。 | [文档](https://loom.clickhouse.com/docs/) · [仓库](https://github.com/ClickHouse/loom) · [MCP](https://loom.clickhouse.com/docs/reference/mcp) |
| ClickHouse MCP | MCP | `uvx mcp-clickhouse` | 数据与监控 | ClickHouse | 官方 | ClickHouse 官方开源 MCP Server（mcp-clickhouse），让 AI 客户端浏览数据库/表并执行只读或授权写入的 SQL 查询。 | [文档](https://github.com/ClickHouse/mcp-clickhouse) · [MCP](https://github.com/ClickHouse/mcp-clickhouse) |
| CockroachDB | CLI+MCP | `cockroach` | 数据与监控 | Cockroach Labs | 官方 | CockroachDB 官方 CLI（cockroach）管理与连接数据库集群，并官方提供 CockroachDB MCP Server（go install 或 Docker）供 AI 查询数据库。 | [文档](https://github.com/cockroachdb/cockroach) · [MCP](https://github.com/cockroachdb/cockroachdb-mcp-server) |
| Confluent | CLI+MCP | `confluent` | 数据与监控 | Confluent | 官方 | Confluent 官方 CLI（confluent）管理 Kafka/Confluent Cloud 资源，另官方提供开源 mcp-confluent 与托管 MCP Server。 | [文档](https://docs.confluent.io/confluent-cli/current/overview.html) · [仓库](https://github.com/confluentinc/cli) · [MCP](https://docs.confluent.io/cloud/current/ai/ai-tools/managed-mcp-server.html) |
| Databricks | CLI+MCP | `databricks` | 数据与监控 | Databricks | 官方 | Databricks 官方 CLI（databricks）管理 workspace、作业与资源，并在 Unity Gateway 中提供 Databricks 托管 MCP（Genie One、Databricks SQL 等）。 | [文档](https://docs.databricks.com/aws/en/dev-tools/cli/install) · [仓库](https://github.com/databricks/cli) · [MCP](https://docs.databricks.com/aws/en/agents/mcp-tools) |
| Datadog | CLI+MCP | `datadog-ci` | 数据与监控 | Datadog | 官方 | Datadog 官方 CI/CD 集成 CLI，用于在流水线中集成 Datadog 产品、CI 可见性与源码映射上传。 | [文档](https://github.com/DataDog/datadog-ci) · [MCP](https://docs.datadoghq.com/mcp_server/) |
| Dynatrace | MCP | `配置远程 MCP URL（见官方文档）` | 数据与监控 | Dynatrace | 官方 | Dynatrace 官方托管 MCP server（dynatrace-mcp），提供 DQL 生成/解释、问题查询、K8s 事件、文档搜索等工具。 | [文档](https://docs.dynatrace.com/latest/intelligence/dynatrace-mcp) · [MCP](https://docs.dynatrace.com/latest/intelligence/dynatrace-mcp) |
| Elastic Cloud | CLI | `ecctl` | 数据与监控 | Elastic | 官方 | Elastic 官方 CLI，用于操作 Elastic Cloud 与 Elastic Cloud Enterprise（ECE）API，进行部署与集群运维。 | [文档](https://www.elastic.co/docs/reference/ecctl) · [仓库](https://github.com/elastic/ecctl) |
| Grafana | MCP | `uvx mcp-grafana` | 数据与监控 | Grafana Labs | 官方 | Grafana 官方开源 MCP Server（mcp-grafana），让 AI 查询与管理 Grafana 仪表盘、Prometheus/Loki、告警、Incident 等。 | [文档](https://github.com/grafana/mcp-grafana) · [MCP](https://github.com/grafana/mcp-grafana) |
| Honeycomb | MCP | `claude mcp add honeycomb --transport http https://mcp.honeycomb.io/mcp` | 数据与监控 | Honeycomb | 官方 | Honeycomb 官方托管 MCP Server，让 AI 用自然语言查询 Honeycomb 数据并生成追踪/查询链接。 | [文档](https://docs.honeycomb.io/integrations/mcp/configuration-guide/) · [仓库](https://github.com/honeycombio/honeycomb-mcp-in-ide-onboarding) · [MCP](https://mcp.honeycomb.io/mcp) |
| InfluxData | CLI+MCP | `influx` | 数据与监控 | InfluxData | 官方 | InfluxData 官方 CLI（influx）管理 InfluxDB v2 资源与查询，另官方提供 InfluxDB 3 MCP Server 支持 Core/Enterprise/Cloud 等版本。 | [文档](https://docs.influxdata.com/influxdb/v2/reference/cli/influx/) · [仓库](https://github.com/influxdata/influx-cli) · [MCP](https://github.com/influxdata/influxdb3_mcp_server) |
| Metabase | CLI+MCP | `mb` | 数据与监控 | Metabase | 官方 | Metabase 官方 CLI（mb）在终端登录并管理 Metabase 实例，同时 Metabase 内置 MCP server 让 AI 通过语义层查询数据。 | [文档](https://github.com/metabase/metabase-cli) · [MCP](https://www.metabase.com/docs/latest/ai/mcp) |
| MongoDB Atlas | CLI+MCP | `atlas` | 数据与监控 | MongoDB | 官方 | Atlas CLI 是 MongoDB 官方为 MongoDB Atlas 打造的命令行工具，可管理集群、用户与项目。 | [文档](https://www.mongodb.com/docs/atlas/cli/current/) · [仓库](https://github.com/mongodb/mongodb-atlas-cli) · [MCP](https://www.mongodb.com/docs/mcp-server/overview) |
| New Relic | CLI+MCP | `newrelic` | 数据与监控 | New Relic | 官方 | New Relic 官方 CLI（newrelic）自动化账号与可观测性配置，另官方提供 New Relic MCP 让 AI 查询遥测、告警与 NRQL。 | [文档](https://github.com/newrelic/newrelic-cli) · [MCP](https://docs.newrelic.com/docs/agentic-ai/mcp/overview) |
| PagerDuty | CLI+MCP | `pd` | 数据与监控 | PagerDuty | 官方 | PagerDuty 官方 go-pagerduty 仓库自带的 pd CLI，用于查询和管理 on-call、事件与服务。 | [文档](https://github.com/PagerDuty/go-pagerduty#cli) · [仓库](https://github.com/PagerDuty/go-pagerduty) · [MCP](https://support.pagerduty.com/main/docs/pagerduty-mcp-server) |
| PlanetScale | CLI+MCP | `pscale` | 数据与监控 | PlanetScale | 官方 | PlanetScale 官方 CLI，用于管理数据库分支、连接、schema 差异与部署请求。 | [文档](https://planetscale.com/docs/reference/planetscale-cli) · [仓库](https://github.com/planetscale/cli) · [MCP](https://planetscale.com/docs/connect/mcp) |
| Redis（MCP） | MCP | `uvx --from redis-mcp-server redis-mcp-server` | 数据与监控 | Redis | 官方 | Redis 官方开源 Redis MCP Server（mcp-redis），让 AI 客户端管理 Redis 键、执行操作并集成 Redis 数据库。 | [文档](https://redis.io/docs/latest/integrate/redis-mcp/) · [仓库](https://github.com/redis/mcp-redis) · [MCP](https://redis.io/docs/latest/integrate/redis-mcp/) |
| Sentry | CLI+MCP | `sentry` | 数据与监控 | Sentry | 官方 | Sentry 官方 CLI（v4，命令名 sentry），用于源码映射上传、release 管理、调试与 MCP 启动。 | [文档](https://docs.sentry.io/product/cli/) · [仓库](https://github.com/getsentry/toolkit) · [MCP](https://cli.sentry.dev/commands/mcp/) |
| Snowflake | CLI+MCP | `snow` | 数据与监控 | Snowflake | 官方 | Snowflake 官方 CLI（snow）开发与部署 SQL/Snowpark/Streamlit/Native App 项目，并官方提供 Snowflake-managed MCP server 暴露 Cortex Analyst/Search/Agents 等工具。 | [文档](https://docs.snowflake.com/en/developer-guide/snowflake-cli/index) · [仓库](https://github.com/snowflakedb/snowflake-cli) · [MCP](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-mcp) |
| Snyk | CLI+MCP | `snyk` | 数据与监控 | Snyk | 官方 | Snyk 官方 CLI，用于从命令行扫描和监控项目依赖漏洞并辅助修复。 | [文档](https://docs.snyk.io/developer-tools/snyk-cli/overview) · [仓库](https://github.com/snyk/cli) · [MCP](https://docs.snyk.io/developer-tools/ai-and-agent-access) |
| Splunk（ACS CLI） | CLI | `acs` | 数据与监控 | Splunk | 官方 | Splunk 官方 ACS CLI（acs）用于管理 Splunk Cloud Platform 的 Admin Config Service 与多 stack 配置。 | [文档](https://docs.splunk.com/Documentation/SplunkCloud/latest/Config/ACSCLI) · [仓库](https://github.com/splunk/acs-cli) |
| TigerData（Timescale） | CLI+MCP | `tiger` | 数据与监控 | TigerData / Timescale | 官方 | TigerData 官方 CLI（tiger）管理并查询 Tiger Cloud 数据库服务，内置 MCP server（tiger mcp install），另有官方 pg-aiguide 公共 PostgreSQL 文档 MCP 与 Agent Skills。 | [文档](https://github.com/timescale/tiger-cli) · [MCP](https://github.com/timescale/pg-aiguide) |
| Upstash | CLI+MCP | `upstash` | 数据与监控 | Upstash | 官方 | Upstash 官方 CLI（upstash）一条命令为编码代理安装插件与配置，另官方提供远程 Upstash MCP（mcp.upstash.com）与 Context7 文档 MCP。 | [文档](https://github.com/upstash/cli) · [MCP](https://github.com/upstash/mcp-server) |
| Algolia | CLI+MCP | `algolia` | 内容与电商 | Algolia | 官方 | Algolia 官方 CLI，可在终端调用 Algolia API，进行索引导入与配置同步。 | [文档](https://www.algolia.com/doc/tools/cli/get-started/overview/) · [仓库](https://github.com/algolia/cli) · [MCP](https://www.algolia.com/doc/guides/model-context-protocol) |
| BigCommerce | CLI+MCP | `stencil` | 内容与电商 | BigCommerce | 官方 | BigCommerce 官方主题开发 CLI Stencil，可在本地编辑、预览和推送店面主题。 | [文档](https://developer.bigcommerce.com/docs/storefront/stencil/cli/install) · [仓库](https://github.com/bigcommerce/stencil-cli) · [MCP](https://docs.bigcommerce.com/mcp) |
| Contentful | CLI+MCP | `contentful` | 内容与电商 | Contentful | 官方 | Contentful 官方 CLI，可在终端管理内容空间、迁移与内容建模。 | [文档](https://www.contentful.com/developers/docs/tutorials/cli/) · [仓库](https://github.com/contentful/contentful-cli) · [MCP](https://www.contentful.com/developers/docs/tutorials/mcp/) |
| Ghost | CLI | `ghost` | 内容与电商 | Ghost Foundation | 官方 | Ghost 官方 CLI（ghost）用于安装、更新、备份与本地开发自托管 Ghost 站点。 | [文档](https://ghost.org/docs/ghost-cli/) · [仓库](https://github.com/TryGhost/Ghost-CLI) |
| HubSpot | CLI+MCP | `hs` | 内容与电商 | HubSpot | 官方 | HubSpot 官方 CLI，用于将本地开发环境连接到 HubSpot 并管理项目与开发者工具。 | [文档](https://developers.hubspot.com/docs/developer-tooling/local-development/hubspot-cli/install-the-cli) · [仓库](https://github.com/HubSpot/hubspot-cli) · [MCP](https://developers.hubspot.com/docs/developer-tooling/local-development/developer-mcp/setup.md) |
| Klaviyo | CLI | `klaviyo` | 内容与电商 | Klaviyo | 官方 | Klaviyo 官方 CLI（klaviyo）支持登录管理账号、调用营销 API 接口并输出 JSON。 | [文档](https://github.com/klaviyo/klaviyo-cli) |
| Mailchimp | CLI | `mcapi` | 内容与电商 | Intuit / Mailchimp | 官方 | Mailchimp 官方 API CLI（mcapi），按资源/方法调用 Mailchimp Marketing API 并输出 JSON。 | [文档](https://github.com/mailchimp/mailchimp-marketing-cli) |
| Reddit Devvit MCP | MCP | `npx -y @devvit/mcp` | 内容与电商 | Reddit | 官方 | Reddit 官方 MCP Server（devvit-mcp），用于辅助开发 Reddit Developer Platform（Devvit）应用。 | [文档](https://github.com/reddit/devvit-mcp) · [MCP](https://github.com/reddit/devvit-mcp) |
| Salesforce | CLI+MCP | `sf` | 内容与电商 | Salesforce | 官方 | Salesforce 官方 CLI（原 sfdx），用于管理组织、部署元数据与开发 Salesforce 应用。 | [文档](https://github.com/salesforcecli/cli) · [MCP](https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/salesforce-mcp-server.html) |
| Sanity | CLI+MCP | `sanity` | 内容与电商 | Sanity | 官方 | Sanity 官方 CLI，用于从终端操作 Sanity 生态，覆盖内容建模、Studio 脚手架、部署与数据集管理。 | [文档](https://www.sanity.io/docs/apis-and-sdks/cli) · [仓库](https://github.com/sanity-io/sanity) · [MCP](https://www.sanity.io/docs/ai/mcp-server) |
| Shopify | CLI+MCP | `shopify` | 内容与电商 | Shopify | 官方 | Shopify 官方 CLI，用于生成和维护 Shopify 应用、主题及自定义店面。 | [文档](https://shopify.dev/docs/api/shopify-cli) · [仓库](https://github.com/Shopify/cli) · [MCP](https://shopify.dev/docs/apps/build/ai-toolkit) |
| Shopware | CLI | `shopware-cli` | 内容与电商 | Shopware | 官方 | Shopware 官方 CLI（shopware-cli）管理 Shopware 账号、项目与插件开发/构建/迁移。 | [文档](https://github.com/shopware/shopware-cli) |
| Wix | CLI+MCP | `wix` | 内容与电商 | Wix | 官方 | Wix 官方 CLI，提供全局命令用于 Wix 站点开发、本地调试与 Git 集成。 | [文档](https://dev.wix.com/docs/wix-cli/command-reference/introduction) · [MCP](https://dev.wix.com/docs/overview/ai-the-wix-platform/the-wix-mcp) |
| eBay（MCP） | MCP | `npx -y @ebay/npm-public-api-mcp` | 内容与电商 | eBay | 官方 | eBay 官方开源 API MCP Server，让 AI 客户端发现并调用 eBay REST/GraphQL API（当前仅生产环境只读）。 | [文档](https://github.com/eBay/npm-public-api-mcp) · [MCP](https://github.com/eBay/npm-public-api-mcp) |
| Aqara | MCP | `配置远程 MCP https://agent.aqara.com/open/mcp` | 硬件与 IoT | Aqara | 官方 | Aqara 官方 MCP Server，通过远程 MCP 或 Aqara Agent Skills 让 AI 控制智能家居设备、场景、自动化并读取能耗等数据。 | [文档](https://github.com/aqara/aqara-mcp-server) · [MCP](https://agent.aqara.com/open/mcp) |
| Arduino | CLI | `arduino-cli` | 硬件与 IoT | Arduino SA | 官方 | Arduino 官方一体化命令行工具，提供开发板/库管理、草图编译、板卡检测与上传功能。 | [文档](https://arduino.github.io/arduino-cli/1.6/installation/) · [仓库](https://github.com/arduino/arduino-cli) |
| Espressif ESP RainMaker | CLI+MCP | `esp-rainmaker-cli` | 硬件与 IoT | Espressif | 官方 | Espressif 官方 ESP RainMaker CLI（esp-rainmaker-cli）用于登录与配置设备，并官方提供 ESP RainMaker MCP Server 让 AI 管理 IoT 设备与日程。 | [文档](https://github.com/espressif/esp-rainmaker-cli) · [MCP](https://github.com/espressif/esp-rainmaker-mcp) |
| Home Assistant | CLI+MCP | `ha` | 硬件与 IoT | Home Assistant / Open Home Foundation | 官方 | Home Assistant 官方 Supervisor 命令行接口，可管理 Core、应用、备份、网络、主机与系统信息。 | [文档](https://github.com/home-assistant/cli) · [MCP](https://www.home-assistant.io/integrations/mcp_server/) |
| Particle | CLI | `particle` | 硬件与 IoT | Particle Industries | 官方 | Particle 官方命令行工具，用于与 Particle 设备及 Device Cloud 交互，管理设备、编译和烧录固件。 | [文档](https://docs.particle.io/reference/developer-tools/cli/) · [仓库](https://github.com/particle-iot/particle-cli) |
| SmartThings | CLI | `smartthings` | 硬件与 IoT | SmartThings（Samsung） | 官方 | SmartThings 官方 CLI，用于开发 SmartApps、Edge 驱动、设备配置并调用 SmartThings REST API。 | [文档](https://developer.smartthings.com/docs/sdks/cli) · [仓库](https://github.com/SmartThingsCommunity/smartthings-cli) |
| 涂鸦智能 | CLI | `tuya` | 硬件与 IoT | 涂鸦智能（Tuya） | 官方 | 涂鸦官方开源 IoT 设备管理 CLI，基于 Enduser API，支持 3000+ 品类设备查询、控制、通知、统计数据与实时事件订阅，支持 --json 输出。 | [文档](https://github.com/tuya/tuya-smart-control-cli) |
| Agora | CLI | `agora` | 媒体与直播 | Agora | 官方 | Agora 官方 CLI（agora）覆盖登录、项目管理、快速创建可运行示例应用与开发者引导。 | [文档](https://agoraio.github.io/cli/) · [仓库](https://github.com/AgoraIO/cli) |
| LiveKit | CLI | `lk` | 媒体与直播 | LiveKit | 官方 | LiveKit 官方 CLI（lk）管理 LiveKit Cloud/自托管项目、房间、Token、Egress 与 Agents。 | [文档](https://github.com/livekit/livekit-cli) |
| Twitch | CLI | `twitch` | 媒体与直播 | Twitch | 官方 | Twitch 官方开发用 CLI，支持 API 调用、EventSub 事件、模拟 API、令牌与配置管理。 | [文档](https://github.com/twitchdev/twitch-cli) |
| Backblaze B2 | CLI | `b2` | 存储与文件 | Backblaze | 官方 | Backblaze 官方开源 B2 命令行工具（b2），用于管理 B2 Cloud Storage 存储桶、文件与权限。 | [文档](https://b2-command-line-tool.readthedocs.io/) · [仓库](https://github.com/Backblaze/B2_Command_Line_Tool) |
| Box | CLI+MCP | `box` | 存储与文件 | Box | 官方 | Box 官方 npm 命令行工具，可在终端、脚本和 AI Agent 中管理 Box 内容与自动化任务。 | [文档](https://developer.box.com/guides/cli/) · [仓库](https://github.com/box/boxcli) · [MCP](https://developer.box.com/guides/box-mcp/) |
| Cloudinary | CLI | `cld` | 存储与文件 | Cloudinary | 官方 | Cloudinary 官方 CLI，可调用 Admin/Upload/Collections API 并在本地执行上传、同步、迁移等操作。 | [文档](https://cloudinary.com/documentation/cloudinary_cli) · [仓库](https://github.com/cloudinary/cloudinary-cli) |
| Dropbox | CLI | `dbxcli` | 存储与文件 | Dropbox | 官方 | Dropbox 官方 GitHub 组织内的开源命令行工具，用于在终端管理文件、共享链接与团队工作流。 | [文档](https://github.com/dropbox/dbxcli) |
| MEGA | CLI+MCP | `mega-*（MEGAcmd）` | 存储与文件 | MEGA | 官方 | MEGA 官方命令行工具 MEGAcmd（mega-* 命令族）管理云盘文件，另官方提供 MEGA Cloud MCP Server 让 AI 操作 MEGA 账号。 | [文档](https://github.com/meganz/MEGAcmd) · [MCP](https://github.com/meganz/mega-mcp) |
| ownCloud oCIS（MCP） | MCP | `docker run -e OCIS_URL=... -e OCIS_ACCESS_TOKEN=... owncloud/ocis-mcp-server` | 存储与文件 | ownCloud | 官方 | ownCloud 官方 oCIS MCP Server，暴露 80 个工具覆盖用户、组、空间、文件、分享、搜索、通知与 App Token 等管理操作。 | [文档](https://github.com/owncloud/ocis-mcp-server) · [MCP](https://github.com/owncloud/ocis-mcp-server) |
| rclone | CLI | `rclone` | 存储与文件 | rclone 项目 | 社区 | 开源命令行云存储同步与管理工具，支持 Dropbox、Box、S3、Google Drive 等 70+ 远端存储。 | [文档](https://rclone.org/docs/) · [仓库](https://github.com/rclone/rclone) |
<!-- INDEX:END -->

## 待排查（附文档链接）

只有线索、尚未核实的候选平台。**每条都带官方文档链接**，需要时直接点开核实，不用重新搜索；核实完就把该条从 `data/backlog.yaml` 搬到 `data/registry.yaml`。

<!-- BACKLOG:BEGIN -->
### 内容与电商

| 平台 | 命令 | 状态 | 说明 | 文档 |
| --- | --- | --- | --- | --- |
| WooCommerce | — | 仅 API | 官方仓库 woocommerce/wc-mcp-ability 明确标注 DEMO TOOL - NOT PRODUCTION READY，仅演示 WordPress Abilities API + MCP Adapter 集成；暂无官方生产可用 CLI/MCP，正式 MCP 依赖官方 WordPress MCP Adapter（开发者预览） | [文档](https://github.com/woocommerce/wc-mcp-ability) |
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
