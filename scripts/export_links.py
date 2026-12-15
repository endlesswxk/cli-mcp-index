# -*- coding: utf-8 -*-
"""导出全部链接为 LINKS.md，方便整份取用/发给别人。

用法：python scripts/export_links.py
输出：LINKS.md（表格 + 末尾纯链接清单，可直接复制）
"""
from __future__ import print_function

import io
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "LINKS.md")

STATUS_LABEL = {"official": "官方", "community": "社区", "unverified": "待核实", "none": "无官方"}
BACKLOG_STATUS = {"todo": "待排查", "待核实": "待核实", "api-only": "仅 API"}
KIND_LABEL = {"cli": "CLI", "mcp": "MCP", "both": "CLI+MCP"}


def load(name):
    with io.open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def cell(v):
    return str(v or "").replace("|", "\\|")


def main():
    entries = load("registry.yaml").get("entries") or []
    items = load("backlog.yaml").get("items") or []

    lines = [
        "# 链接总表",
        "",
        "> 由 `python scripts/export_links.py` 从 `data/` 生成，请勿手改。",
        "> 已核实 **%d** 条，待排查 **%d** 条。" % (len(entries), len(items)),
        "",
        "## 已核实",
        "",
        "| 平台 | 口子 | 命令 | 厂商 | 状态 | 文档 | 仓库 | MCP |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for e in sorted(entries, key=lambda x: (x["category"], x["name"])):
        repo = e.get("repo") or ""
        lines.append(
            "| %s | %s | `%s` | %s | %s | %s | %s | %s |"
            % (
                cell(e["name"]),
                KIND_LABEL[e.get("kind") or "cli"],
                cell(e["cli"]),
                cell(e["vendor"]),
                STATUS_LABEL[e["official"]],
                e["docs"],
                repo if repo and repo != e["docs"] else "—",
                e.get("mcp") or "—",
            )
        )

    lines += ["", "## 待排查", "", "| 平台 | 命令 | 类别 | 状态 | 文档 |", "| --- | --- | --- | --- | --- |"]
    for x in sorted(items, key=lambda r: (r["category"], r["name"])):
        lines.append(
            "| %s | %s | %s | %s | %s |"
            % (
                cell(x["name"]),
                ("`%s`" % cell(x["cli"])) if x.get("cli") else "—",
                cell(x["category"]),
                BACKLOG_STATUS[x["status"]],
                x["docs"],
            )
        )

    urls = []
    for e in entries:
        urls.append(e["docs"])
        if e.get("repo") and e["repo"] != e["docs"]:
            urls.append(e["repo"])
        if e.get("mcp"):
            urls.append(e["mcp"])
    for x in items:
        urls.append(x["docs"])
    uniq = []
    for u in urls:
        if u not in uniq:
            uniq.append(u)

    lines += ["", "## 纯链接清单（%d 条，去重）" % len(uniq), "", "```text"]
    lines += uniq
    lines += ["```", ""]

    with io.open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(lines))
    print("已生成 LINKS.md：%d 条记录，%d 条唯一链接" % (len(entries) + len(items), len(uniq)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
