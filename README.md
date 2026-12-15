# CLI 开放登记册

记录**哪些平台 / 应用 / 网站已经开放了官方命令行（CLI）**，以及它们的命令名、安装方式、覆盖范围和来源链接。

## 为什么记这个

2025 年下半年开始，一批 SaaS 和协作平台陆续开源官方 CLI，目的很明确：让 AI Agent 能在终端里直接操作它们（飞书 `lark-cli`、钉钉 `dws`、企业微信 `wecom-cli` 几乎是连着几天发布的）。这类"Agent 入口"变化很快，散落在各家公告里，需要一处集中、可核实的账本。

采集原则：

- **只信官方来源**：官网文档或官方 GitHub 仓库；社区实现单独标注 `community`，不混在官方里。
- **每条都带来源链接和核实日期**：`verified_at` 字段，没核实过的进待排查清单，不写进主表。
- **不猜安装命令**：没从官方文档看到确切命令的，写「见官方文档」。

## 统计

<!-- STATS:BEGIN -->
- 已核实条目：**13**
- 其中官方 CLI：**11**｜社区实现：**1**｜待核实：**1**
- 待排查候选：**70**（其中待核实线索 8）
- 最后更新：2026-12-15
<!-- STATS:END -->

## 登记表

<!-- INDEX:BEGIN -->
| 平台 | 命令 | 类别 | 厂商 | 状态 | 说明 | 来源 |
| --- | --- | --- | --- | --- | --- | --- |
| Slack | `slack` | 办公协作 | Salesforce | 官方 | 官方 CLI，用于创建、运行、部署 Slack App，管理 triggers 与 datastore。 | [文档](https://docs.slack.dev/tools/slack-cli/) |
| 企业微信 | `wecom-cli` | 办公协作 | 腾讯 | 官方 | 官方开源（Rust 实现），覆盖消息、邮件、文档、待办、日程、会议、微盘、通讯录等业务能力。 | [文档](https://open.work.weixin.qq.com/help2/pc/21676) · [仓库](https://github.com/WecomTeam/wecom-cli) |
| 钉钉 | `dws` | 办公协作 | 阿里巴巴 | 官方 | DingTalk Workspace CLI，官方开源，覆盖 13 个产品共 159 条命令，含 Raw API 直连与服务端 Token 自动管理。 | [文档](https://open.dingtalk.com/dingtalk-cli) · [仓库](https://github.com/DingTalk-Real-AI/dingtalk-workspace-cli) |
| 飞书 / Lark | `lark-cli` | 办公协作 | 字节跳动 | 官方 | 官方开源的 Agent-Native CLI，覆盖消息、文档、多维表格、表格、日历、邮件、任务、会议等 200+ 命令。 | [文档](https://open.feishu.cn/document/mcp_open_tools/feishu-cli-let-ai-actually-do-your-work-in-feishu) · [仓库](https://github.com/larksuite/cli) |
| Notion | `notion` | 办公协作 | Notion | 待核实 | 有报道称 Notion 2026 年推出 Developer Platform 并包含 CLI，但尚未从官方文档确认命令名与安装方式。 | [文档](https://developers.notion.com/) |
| Atlassian（Jira / Confluence） | `acli` | 研发管理 | Atlassian | 官方 | Atlassian 官方 CLI，在终端里操作组织与产品，目前以 Jira 能力为主。 | [文档](https://developer.atlassian.com/cloud/acli/guides/introduction/) |
| Linear | `linear` | 研发管理 | Linear | 社区 | 无官方 CLI；社区实现较活跃，如 schpet/linear-cli、linearis，均面向 AI Agent 场景输出 JSON。 | [文档](https://github.com/schpet/linear-cli) |
| Figma（Code Connect） | `figma connect` | 建站与设计 | Figma | 官方 | 官方 Code Connect CLI，用于连接、发布、取消发布设计组件与代码组件的映射。 | [文档](https://developers.figma.com/docs/code-connect/quickstart-guide/) |
| Webflow | `webflow` | 建站与设计 | Webflow | 官方 | 官方 CLI，管理 sites / CMS / assets / Webflow Cloud，devlink 可把设计组件导出为本地 React 代码。 | [文档](https://developers.webflow.com/cli/reference/webflow-cli) |
| 火山引擎 | `ve` | 云与基础设施 | 字节跳动 | 官方 | 统一命令行入口，提供通用 OpenAPI 调用、凭证与 profile 管理、SSO/控制台登录，以及 Skill 与 MCP 能力。 | [文档](https://www.volcengine.com/docs/83927/1176799) · [仓库](https://github.com/volcengine/volcengine-cli) |
| Codex | `codex` | AI 与模型 | OpenAI | 官方 | 官方开源编码代理 CLI，在终端里读改代码、执行命令、跑可复现的自动化任务。 | [文档](https://github.com/openai/codex) |
| Kimi Code | `kimi` | AI 与模型 | 月之暗面 Moonshot AI | 官方 | 官方开源终端编码代理，可读写代码、执行 shell、抓取网页，也支持 ACP 编辑器集成。 | [文档](https://github.com/MoonshotAI/kimi-code) |
| OpenAI API | `openai` | AI 与模型 | OpenAI | 官方 | 官方 API 命令行工具，覆盖 Responses、结构化输出、图像、语音等接口调用。 | [文档](https://developers.openai.com/api/docs/libraries/openai-cli) |
<!-- INDEX:END -->

## 待排查

尚未核实的候选平台按类别列在 [data/backlog.yaml](data/backlog.yaml)，排查完一条就搬到 `registry.yaml`。

## 怎么加一条

1. 打开 `data/registry.yaml`，照现有条目补一条（字段定义见 [docs/采集规范.md](docs/采集规范.md)）。
2. 运行 `python scripts/render_readme.py` 重新生成本文件的统计和登记表。
3. `git add -A && git commit -m "add: <平台名>"`。

## 项目结构

```
cli-open-registry/
├── README.md                  # 本文件（统计与登记表由脚本生成，勿手改标记块内内容）
├── docs/采集规范.md            # 字段定义、判定标准、核实流程
├── data/registry.yaml         # 已核实条目（唯一数据源）
├── data/backlog.yaml          # 待排查候选
└── scripts/render_readme.py   # 从数据生成 README 的统计与表格
```

## 判定标准速记

| 情况 | 归到哪 |
| --- | --- |
| 官方发布、官方维护的 CLI | `registry.yaml`，`official: official` |
| 官方没有，但社区维护质量高、有人在用 | `registry.yaml`，`official: community`（说明里写清"无官方"） |
| 只有 API / SDK，没有 CLI | 不进表；如值得记，在 backlog 里备注 `api-only` |
| 有传闻或媒体报道，未见官方文档 | `backlog.yaml`，`status: 待核实` |
