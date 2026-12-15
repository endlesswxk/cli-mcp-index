# AGENTS.md —— 给 AI Agent 的使用说明

这个仓库是**平台 Agent 入口的索引**：哪个平台向 Agent 开放了口子——官方 CLI 和／或官方 MCP——命令叫什么、怎么装、文档在哪。

## 什么时候用它

当任务需要「操作某个平台 / 应用 / 网站」时——发飞书消息、建 Jira 单、部署到 Vercel、传文件到 Box、查 Stripe 支付——**先来这里查，不要先联网搜**。

## 查询顺序（按这个来，别跳步）

1. `view/index.jsonl` —— **AI 首选**。一行一条，字段固定（`source` `id` `name` `vendor` `category` `cli` `kind` `official` `summary` `docs` `repo` `mcp` `install` `verified_at`），`source` 为 `backlog` 的是未核实线索。最省 token。远端可直接抓：`https://endlesswxk.github.io/cli-mcp-index/index.jsonl`。
2. `data/registry.yaml` —— 需要看注释、补充信息时读原文件。
3. `data/backlog.yaml` —— 没在 registry 里就到这找，`docs` 同样是官方文档入口。
4. 两边都没有，才允许联网搜索；核实后按下面「写回」补进来。

## 取用方式

- **要命令和安装方式**：读 `install`；只有「见官方文档」时，抓 `docs` 链接里的页面取。
- **要看文档原文**：直接 `webfetch docs` 字段的链接，不要用搜索引擎绕。
- **要判断能不能自动化**：看 `auth` 和 `summary`。需要浏览器交互登录且没提供 token/device code 的，脚本化成本高。
- **需要 MCP 而不是 CLI**：看 `mcp` 字段；`kind` 为 `both` 表示两条路都有。能用 CLI 就用 CLI——可管道、可组合、调试简单；MCP 适合模型直接调工具的场景。
- **别去 mcp.so 找答案**：那是第三方聚合目录，收的是社区 MCP server；这里只认平台官方入口。
- **要判断是不是官方**：看 `official`。`community` 表示第三方实现，能力与稳定性不作保证；`unverified` 表示线索未证实；`none` 表示查证过确实没有 CLI。

快速定位某平台（PowerShell 示例）：

```powershell
python -c "import yaml,io;d=yaml.safe_load(io.open('data/registry.yaml',encoding='utf-8'));print([e for e in d['entries'] if 'feishu' in e['name'].lower() or 'feishu' in e['id']])"
```

或者直接用 ripgrep 搜名字/命令名：

```powershell
rg -n "飞书|feishu|lark-cli" data/
```

## 写回规则

1. 新核实一条：在 `data/registry.yaml` 的对应类别下加条目，**必填** `id` `name` `vendor` `category` `cli` `official` `summary` `docs` `verified_at`。
2. `docs` 必须是官方域名下的文档页（不是博客、不是公众号文章）。
3. `install` 只写官方文档里明确给出的命令；没看到就写「见官方文档」。
4. 平台有官方 MCP 时补 `mcp` 链接并把 `kind` 改成 `both`；校验脚本会检查 `kind` 含 mcp 却没填 `mcp` 的情况。
5. 从 backlog 搬到 registry 后，把 backlog 里的那条删掉。
6. 跑 `python scripts/render_readme.py` 和 `python scripts/export_links.py`，再 `git commit`，不要手改 README/LINKS 的标记块内容。
7. 提交前可跑 `python scripts/check_links.py --only registry` 自检链接；CI 也会查，404 会让构建变红。

## 不要做的事

- 不要把「有开放 API」当成「有 CLI」。
- 不要凭记忆写安装命令；没核实就留空或指向文档。
- 不要把社区 CLI 标成 `official`。
- 不要为了凑数把同一个平台的 API CLI 和编码代理 CLI 混成一条（例如 OpenAI 的 `openai` 与 Codex 的 `codex` 是两条）。
