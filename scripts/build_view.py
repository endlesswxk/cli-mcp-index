# -*- coding: utf-8 -*-
"""从 data/ 生成两种视图：
  view/index.html   —— 单文件页面，可切换「人查找」/「AI 查询」
  view/index.json   —— 完整结构化数据
  view/index.jsonl  —— 一行一条，给 AI 直接读（最省 token）

用法：python scripts/build_view.py
"""
from __future__ import print_function

import io
import json
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "view")

STATUS_LABEL = {"official": "官方", "community": "社区", "unverified": "待核实", "none": "无官方"}
BACKLOG_STATUS = {"todo": "待排查", "待核实": "待核实", "api-only": "仅 API"}
KIND_LABEL = {"cli": "CLI", "mcp": "MCP", "both": "CLI+MCP"}


def load(name):
    with io.open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def build_payload():
    entries = load("registry.yaml").get("entries") or []
    items = load("backlog.yaml").get("items") or []

    rows = []
    for e in entries:
        rows.append(
            {
                "source": "registry",
                "id": e["id"],
                "name": e["name"],
                "vendor": e["vendor"],
                "category": e["category"],
                "cli": e["cli"],
                "kind": e.get("kind") or "cli",
                "official": e["official"],
                "summary": e["summary"],
                "docs": e["docs"],
                "repo": e.get("repo") or "",
                "mcp": e.get("mcp") or "",
                "install": e.get("install") or "",
                "verified_at": str(e["verified_at"]),
            }
        )
    for x in items:
        rows.append(
            {
                "source": "backlog",
                "id": "",
                "name": x["name"],
                "vendor": "",
                "category": x["category"],
                "cli": x.get("cli") or "",
                "kind": "",
                "official": x["status"],
                "summary": x["hint"],
                "docs": x["docs"],
                "repo": "",
                "mcp": "",
                "install": "",
                "verified_at": "",
            }
        )

    verified = [r for r in rows if r["source"] == "registry"]
    counts = {
        "total": len(rows),
        "verified": len(verified),
        "backlog": len(rows) - len(verified),
        "with_mcp": len([r for r in verified if r["kind"] in ("mcp", "both")]),
        "official": len([r for r in verified if r["official"] == "official"]),
        "community": len([r for r in verified if r["official"] == "community"]),
        "unverified": len([r for r in verified if r["official"] == "unverified"]),
        "verified_at": str(max(r["verified_at"] for r in verified)) if verified else "",
    }
    return {"counts": counts, "rows": rows}


def jsonl(rows):
    return "\n".join(json.dumps(r, ensure_ascii=False) for r in rows)


def render_html(payload):
    data = json.dumps(payload, ensure_ascii=False)
    return HTML_TEMPLATE.replace("/*__DATA__*/null", data)


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>CLI / MCP 开放索引</title>
<style>
  :root{
    --bg:#fff; --fg:#1f2328; --muted:#656d76; --line:#d8dee4; --line2:#eaeef2;
    --card:#f6f8fa; --accent:#0969da; --ok:#1a7f37; --warn:#9a6700; --dim:#6e7781;
  }
  @media (prefers-color-scheme: dark){
    :root{ --bg:#0d1117; --fg:#e6edf3; --muted:#8b949e; --line:#30363d; --line2:#21262d;
           --card:#161b22; --accent:#4493f8; --ok:#3fb950; --warn:#d29922; --dim:#8b949e; }
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--fg);
    font:15px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}
  header{padding:28px 24px 0;max-width:1280px;margin:0 auto}
  h1{margin:0 0 4px;font-size:22px;letter-spacing:-.2px}
  .sub{margin:0 0 18px;color:var(--muted);font-size:13px}
  .stats{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}
  .pill{background:var(--card);border:1px solid var(--line);border-radius:999px;
    padding:2px 10px;font-size:12px;color:var(--muted)}
  .tabs{display:flex;gap:4px;border-bottom:1px solid var(--line)}
  .tab{appearance:none;background:none;border:0;border-bottom:2px solid transparent;
    padding:9px 16px;font-size:14px;font-weight:600;color:var(--muted);cursor:pointer;border-radius:6px 6px 0 0}
  .tab:hover{background:var(--card);color:var(--fg)}
  .tab.active{color:var(--fg);border-bottom-color:var(--accent)}
  main{max-width:1280px;margin:0 auto;padding:18px 24px 64px}
  .toolbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 12px}
  input[type=search],select{background:var(--bg);color:var(--fg);border:1px solid var(--line);
    border-radius:6px;padding:6px 10px;font-size:13px;font-family:inherit}
  input[type=search]{min-width:280px;flex:1 1 280px}
  .count{margin-left:auto;color:var(--muted);font-size:12px}
  label.chk{display:flex;align-items:center;gap:6px;font-size:13px;color:var(--muted);cursor:pointer}
  table{width:100%;border-collapse:collapse;font-size:13.5px}
  thead th{position:sticky;top:0;background:var(--bg);text-align:left;font-weight:600;
    color:var(--muted);border-bottom:1px solid var(--line);padding:8px 10px;white-space:nowrap}
  tbody td{border-bottom:1px solid var(--line2);padding:8px 10px;vertical-align:top}
  tbody tr:hover{background:var(--card)}
  td.name{font-weight:600;white-space:nowrap}
  code{background:var(--card);border:1px solid var(--line2);border-radius:4px;
    padding:1px 5px;font-size:12.5px;font-family:ui-monospace,SFMono-Regular,Consolas,monospace}
  a{color:var(--accent);text-decoration:none}
  a:hover{text-decoration:underline}
  .badge{display:inline-block;border-radius:999px;padding:0 8px;font-size:11.5px;line-height:18px;
    border:1px solid var(--line);color:var(--muted);white-space:nowrap}
  .b-official{color:var(--ok);border-color:var(--ok)}
  .b-community{color:var(--warn);border-color:var(--warn)}
  .b-both{color:var(--accent);border-color:var(--accent)}
  .b-dim{color:var(--dim)}
  .links a{margin-right:10px;white-space:nowrap}
  .empty{padding:32px;text-align:center;color:var(--muted)}
  #view-ai .hint{color:var(--muted);font-size:13px;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
  #view-ai pre{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:14px;
    overflow:auto;max-height:70vh;font:12.5px/1.55 ui-monospace,SFMono-Regular,Consolas,monospace}
  button.copy{background:var(--card);color:var(--fg);border:1px solid var(--line);
    border-radius:6px;padding:5px 12px;font-size:13px;cursor:pointer;font-family:inherit}
  button.copy:hover{border-color:var(--accent);color:var(--accent)}
  footer{max-width:1280px;margin:0 auto;padding:0 24px 40px;color:var(--dim);font-size:12px}
  @media (max-width:820px){ .hide-sm{display:none} }
</style>
</head>
<body>
<header>
  <h1>CLI / MCP 开放索引</h1>
  <p class="sub">记录平台给 Agent 开的口子：官方 CLI 与官方 MCP。数据源于 <code>data/registry.yaml</code> 与 <code>data/backlog.yaml</code>。</p>
  <div class="stats" id="stats"></div>
  <div class="tabs" role="tablist">
    <button class="tab active" data-view="human">人查找</button>
    <button class="tab" data-view="ai">AI 查询</button>
  </div>
</header>
<main>
  <section id="view-human">
    <div class="toolbar">
      <input type="search" id="q" placeholder="搜平台 / 命令 / 厂商 / 说明…">
      <select id="cat"><option value="">全部类别</option></select>
      <select id="status">
        <option value="">全部状态</option>
        <option value="official">官方</option>
        <option value="community">社区</option>
        <option value="unverified">待核实</option>
        <option value="todo">待排查</option>
      </select>
      <label class="chk"><input type="checkbox" id="showBacklog"> 显示待排查</label>
      <span class="count" id="count"></span>
    </div>
    <table>
      <thead>
        <tr>
          <th>平台</th><th>口子</th><th>命令</th><th class="hide-sm">类别</th>
          <th>状态</th><th class="hide-sm">厂商</th><th>说明</th><th>链接</th>
        </tr>
      </thead>
      <tbody id="rows"></tbody>
    </table>
    <div class="empty" id="empty" hidden>没有匹配的条目</div>
  </section>

  <section id="view-ai" hidden>
    <p class="hint">
      <span>JSONL：一行一条，字段固定，可直接粘给 AI；也可让 AI 读 <code>view/index.jsonl</code>。</span>
      <button class="copy" id="copy">复制全部</button>
    </p>
    <pre id="jsonl"></pre>
  </section>
</main>
<footer>由 <code>python scripts/build_view.py</code> 生成，勿手改。数据最后核实时：<span id="lastly"></span></footer>

<script>
const DATA = /*__DATA__*/null;
const STATUS = {official:"官方", community:"社区", unverified:"待核实", none:"无官方", todo:"待排查", 待核实:"待核实", "api-only":"仅 API"};
const KIND = {cli:"CLI", mcp:"MCP", both:"CLI+MCP", "":"—"};

function badge(text, cls){ return `<span class="badge ${cls||""}">${text}</span>`; }
function esc(s){ return String(s==null?"":s).replace(/[&<>"]/g, c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])); }

function renderStats(){
  const c = DATA.counts;
  document.getElementById("stats").innerHTML = [
    `<span class="pill">已核实 ${c.verified}</span>`,
    `<span class="pill">官方 ${c.official}</span>`,
    `<span class="pill">社区 ${c.community}</span>`,
    `<span class="pill">待核实 ${c.unverified}</span>`,
    `<span class="pill">含 MCP ${c.with_mcp}</span>`,
    `<span class="pill">待排查 ${c.backlog}</span>`
  ].join("");
  document.getElementById("lastly").textContent = c.verified_at || "-";
}

function fillCategories(){
  const sel = document.getElementById("cat");
  const cats = [...new Set(DATA.rows.map(r=>r.category))];
  cats.forEach(c=>{
    const o = document.createElement("option");
    o.value = c; o.textContent = c; sel.appendChild(o);
  });
}

function rowHtml(r){
  const isVerified = r.source === "registry";
  const statusCls = r.official === "official" ? "b-official"
    : r.official === "community" ? "b-community"
    : r.official === "unverified" ? "b-dim" : "b-dim";
  const kindCls = r.kind === "both" ? "b-both" : (r.kind === "mcp" ? "b-both" : "b-dim");
  const links = [`<a href="${esc(r.docs)}" target="_blank" rel="noopener">文档</a>`];
  if (r.repo) links.push(`<a href="${esc(r.repo)}" target="_blank" rel="noopener">仓库</a>`);
  if (r.mcp) links.push(`<a href="${esc(r.mcp)}" target="_blank" rel="noopener">MCP</a>`);
  return `<tr data-source="${r.source}">
    <td class="name">${esc(r.name)}</td>
    <td>${badge(KIND[r.kind] || "—", kindCls)}</td>
    <td>${r.cli ? `<code>${esc(r.cli)}</code>` : "—"}</td>
    <td class="hide-sm">${esc(r.category)}</td>
    <td>${badge(STATUS[r.official] || r.official, statusCls)}</td>
    <td class="hide-sm">${esc(r.vendor) || "—"}</td>
    <td>${esc(r.summary)}</td>
    <td class="links">${links.join("")}</td>
  </tr>`;
}

function renderTable(){
  const q = document.getElementById("q").value.trim().toLowerCase();
  const cat = document.getElementById("cat").value;
  const status = document.getElementById("status").value;
  const showBacklog = document.getElementById("showBacklog").checked;

  const rows = DATA.rows.filter(r=>{
    if (r.source === "backlog" && !showBacklog) return false;
    if (cat && r.category !== cat) return false;
    if (status && r.official !== status) return false;
    if (!q) return true;
    return [r.name, r.cli, r.vendor, r.summary, r.category, r.id].join(" ").toLowerCase().includes(q);
  });

  document.getElementById("rows").innerHTML = rows.map(rowHtml).join("");
  document.getElementById("empty").hidden = rows.length > 0;
  document.getElementById("count").textContent = `${rows.length} / ${DATA.rows.length} 条`;
}

function renderAi(){
  document.getElementById("jsonl").textContent =
    DATA.rows.map(r=>JSON.stringify(r)).join("\n");
}

document.querySelectorAll(".tab").forEach(btn=>{
  btn.addEventListener("click", ()=>{
    document.querySelectorAll(".tab").forEach(b=>b.classList.toggle("active", b===btn));
    const view = btn.dataset.view;
    document.getElementById("view-human").hidden = view !== "human";
    document.getElementById("view-ai").hidden = view !== "ai";
    history.replaceState(null, "", "#" + view);
  });
});

["q","cat","status","showBacklog"].forEach(id=>{
  document.getElementById(id).addEventListener("input", renderTable);
});

document.getElementById("copy").addEventListener("click", async ()=>{
  const text = document.getElementById("jsonl").textContent;
  try{ await navigator.clipboard.writeText(text); }
  catch(e){ const ta=document.createElement("textarea"); ta.value=text;
    document.body.appendChild(ta); ta.select(); document.execCommand("copy"); ta.remove(); }
  const b = document.getElementById("copy");
  const old = b.textContent; b.textContent = "已复制";
  setTimeout(()=>{ b.textContent = old; }, 1200);
});

renderStats(); fillCategories(); renderTable(); renderAi();
const hash = location.hash.replace("#","");
if (hash === "ai") document.querySelector('.tab[data-view="ai"]').click();
</script>
</body>
</html>
"""


def main():
    payload = build_payload()
    if not os.path.isdir(OUT_DIR):
        os.makedirs(OUT_DIR)

    with io.open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8", newline="") as f:
        f.write(render_html(payload))
    with io.open(os.path.join(OUT_DIR, "index.json"), "w", encoding="utf-8", newline="") as f:
        f.write(json.dumps(payload, ensure_ascii=False, indent=2))
    with io.open(os.path.join(OUT_DIR, "index.jsonl"), "w", encoding="utf-8", newline="") as f:
        f.write(jsonl(payload["rows"]) + "\n")

    print(
        "已生成 view/：index.html、index.json、index.jsonl（%d 条，已核实 %d，待排查 %d）"
        % (payload["counts"]["total"], payload["counts"]["verified"], payload["counts"]["backlog"])
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
