# -*- coding: utf-8 -*-
"""从 data/registry.yaml 与 data/backlog.yaml 生成 README.md 的统计、登记表、待排查表。

用法：python scripts/render_readme.py [--check]
  --check 只校验数据、不写文件（提交前用）
"""
from __future__ import print_function

import io
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, "data", "registry.yaml")
BACKLOG = os.path.join(ROOT, "data", "backlog.yaml")
README = os.path.join(ROOT, "README.md")

STATS_BEGIN, STATS_END = "<!-- STATS:BEGIN -->", "<!-- STATS:END -->"
INDEX_BEGIN, INDEX_END = "<!-- INDEX:BEGIN -->", "<!-- INDEX:END -->"
BACKLOG_BEGIN, BACKLOG_END = "<!-- BACKLOG:BEGIN -->", "<!-- BACKLOG:END -->"

# 类别顺序（与 docs/采集规范.md 的类别表一致）
CATEGORY_ORDER = [
    "办公协作",
    "研发管理",
    "建站与设计",
    "云与基础设施",
    "AI 与模型",
    "支付与短信",
    "数据与监控",
    "内容与电商",
    "硬件与 IoT",
    "媒体与直播",
    "存储与文件",
]

STATUS_LABEL = {
    "official": "官方",
    "community": "社区",
    "unverified": "待核实",
    "none": "无官方",
}

BACKLOG_STATUS_LABEL = {
    "todo": "待排查",
    "待核实": "待核实",
    "api-only": "仅 API",
}

REQUIRED_REGISTRY = ("id", "name", "vendor", "category", "cli", "official", "summary", "docs", "verified_at")
REQUIRED_BACKLOG = ("name", "category", "hint", "docs", "status")

KIND_LABEL = {"cli": "CLI", "mcp": "MCP", "both": "CLI+MCP"}


def load(path):
    with io.open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def validate_registry(entries):
    problems = []
    seen = set()
    for i, e in enumerate(entries):
        label = e.get("id") or "#%d" % (i + 1)
        for field in REQUIRED_REGISTRY:
            if not e.get(field):
                problems.append("registry:%s 缺少必填字段 %s" % (label, field))
        if e.get("official") not in STATUS_LABEL:
            problems.append("registry:%s 的 official 取值非法：%r" % (label, e.get("official")))
        if e.get("category") not in CATEGORY_ORDER:
            problems.append("registry:%s 的 category 不在类别表里：%r" % (label, e.get("category")))
        if e.get("id") in seen:
            problems.append("registry:%s 的 id 重复" % label)
        seen.add(e.get("id"))
        kind = e.get("kind") or "cli"
        if kind not in KIND_LABEL:
            problems.append("registry:%s 的 kind 取值非法：%r（只能是 cli/mcp/both）" % (label, kind))
        if kind in ("mcp", "both") and not e.get("mcp"):
            problems.append("registry:%s 声明了 %s 但缺少 mcp 链接" % (label, kind))
        if (e.get("check") or "strict") not in ("strict", "warn"):
            problems.append("registry:%s 的 check 取值非法：%r（只能是 strict/warn）" % (label, e.get("check")))
    return problems


def validate_backlog(items):
    problems = []
    for i, x in enumerate(items):
        label = x.get("name") or "#%d" % (i + 1)
        for field in REQUIRED_BACKLOG:
            if not x.get(field):
                problems.append("backlog:%s 缺少必填字段 %s" % (label, field))
        if x.get("status") not in BACKLOG_STATUS_LABEL:
            problems.append("backlog:%s 的 status 取值非法：%r" % (label, x.get("status")))
        if x.get("category") not in CATEGORY_ORDER:
            problems.append("backlog:%s 的 category 不在类别表里：%r" % (label, x.get("category")))
        if x.get("docs") and not str(x["docs"]).startswith("http"):
            problems.append("backlog:%s 的 docs 不是 http(s) 链接" % label)
    return problems


def group_by_category(rows):
    groups = {}
    for row in rows:
        groups.setdefault(row["category"], []).append(row)
    ordered = [(c, groups[c]) for c in CATEGORY_ORDER if c in groups]
    ordered += [(c, groups[c]) for c in groups if c not in CATEGORY_ORDER]
    return ordered


def build_stats(entries, backlog):
    counts = {}
    for e in entries:
        counts[e["official"]] = counts.get(e["official"], 0) + 1
    with_mcp = len([e for e in entries if (e.get("kind") or "cli") in ("mcp", "both")])
    todo = len([x for x in backlog if x.get("status") == "todo"])
    pending = len([x for x in backlog if x.get("status") == "待核实"])
    api_only = len([x for x in backlog if x.get("status") == "api-only"])
    with_docs = len([x for x in backlog if x.get("docs")])
    parts = [
        "- 已核实条目：**%d**（其中同时提供官方 MCP 的：%d）" % (len(entries), with_mcp),
        "- 其中官方 CLI：**%d**｜社区实现：**%d**｜待核实：**%d**"
        % (counts.get("official", 0), counts.get("community", 0), counts.get("unverified", 0)),
        "- 待排查候选：**%d**（待核实线索 %d，仅 API %d；附文档链接 %d 条）"
        % (len(backlog), pending, api_only, with_docs),
        "- 最后更新：%s" % (max([e["verified_at"] for e in entries]) if entries else "-"),
    ]
    return "\n".join(parts)


def build_index(entries):
    lines = [
        "| 平台 | 口子 | 命令 | 类别 | 厂商 | 状态 | 说明 | 来源 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    ordered = sorted(
        entries,
        key=lambda e: (CATEGORY_ORDER.index(e["category"]), e["official"] != "official", e["name"]),
    )
    for e in ordered:
        source = "[文档](%s)" % e["docs"]
        if e.get("repo") and e["repo"] != e["docs"]:
            source += " · [仓库](%s)" % e["repo"]
        if e.get("mcp"):
            source += " · [MCP](%s)" % e["mcp"]
        lines.append(
            "| %s | %s | `%s` | %s | %s | %s | %s | %s |"
            % (
                cell(e["name"]),
                KIND_LABEL[e.get("kind") or "cli"],
                cell(e["cli"]),
                cell(e["category"]),
                cell(e["vendor"]),
                STATUS_LABEL[e["official"]],
                cell(e["summary"]),
                source,
            )
        )
    return "\n".join(lines)


def build_backlog(items):
    out = []
    for category, rows in group_by_category(items):
        out.append("### %s" % category)
        out.append("")
        out.append("| 平台 | 命令 | 状态 | 说明 | 文档 |")
        out.append("| --- | --- | --- | --- | --- |")
        for x in sorted(rows, key=lambda r: r["name"]):
            out.append(
                "| %s | %s | %s | %s | [文档](%s) |"
                % (
                    cell(x["name"]),
                    ("`%s`" % cell(x["cli"])) if x.get("cli") else "—",
                    BACKLOG_STATUS_LABEL[x["status"]],
                    cell(x["hint"]),
                    x["docs"],
                )
            )
        out.append("")
    return "\n".join(out)


def replace_block(text, begin, end, body):
    if begin not in text or end not in text:
        raise SystemExit("README 里找不到标记 %s / %s" % (begin, end))
    head, rest = text.split(begin, 1)
    _, tail = rest.split(end, 1)
    return head + begin + "\n" + body.strip() + "\n" + end + tail


def main():
    entries = load(REGISTRY).get("entries") or []
    backlog = load(BACKLOG).get("items") or []

    problems = validate_registry(entries) + validate_backlog(backlog)
    if problems:
        for p in problems:
            print("[校验失败] " + p, file=sys.stderr)
        return 1

    with io.open(README, encoding="utf-8", newline="") as f:
        text = f.read()

    text = replace_block(text, STATS_BEGIN, STATS_END, build_stats(entries, backlog))
    text = replace_block(text, INDEX_BEGIN, INDEX_END, build_index(entries))
    text = replace_block(text, BACKLOG_BEGIN, BACKLOG_END, build_backlog(backlog))

    if "--check" in sys.argv:
        print("校验通过：%d 条已核实，%d 条待排查" % (len(entries), len(backlog)))
        return 0

    with io.open(README, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("已更新 README.md：%d 条已核实，%d 条待排查" % (len(entries), len(backlog)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
