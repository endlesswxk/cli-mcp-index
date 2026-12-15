# -*- coding: utf-8 -*-
"""从 data/registry.yaml 与 data/backlog.yaml 生成 README.md 的统计与登记表。

用法：python scripts/render_readme.py [--check]
  --check 只校验数据、不写文件（CI/提交前用）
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
    "存储与文件",
]

STATUS_LABEL = {
    "official": "官方",
    "community": "社区",
    "unverified": "待核实",
    "none": "无官方",
}

REQUIRED = ("id", "name", "vendor", "category", "cli", "official", "summary", "docs", "verified_at")


def load(path):
    with io.open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def validate(entries):
    problems = []
    seen = set()
    for i, e in enumerate(entries):
        label = e.get("id") or "#%d" % (i + 1)
        for field in REQUIRED:
            if not e.get(field):
                problems.append("%s 缺少必填字段 %s" % (label, field))
        if e.get("official") not in STATUS_LABEL:
            problems.append("%s 的 official 取值非法：%r" % (label, e.get("official")))
        if e.get("category") not in CATEGORY_ORDER:
            problems.append("%s 的 category 不在类别表里：%r" % (label, e.get("category")))
        if e.get("id") in seen:
            problems.append("%s 的 id 重复" % label)
        seen.add(e.get("id"))
    return problems


def build_stats(entries, backlog):
    counts = {}
    for e in entries:
        counts[e["official"]] = counts.get(e["official"], 0) + 1
    todo = len([x for x in backlog if x.get("status") == "todo"])
    pending = len([x for x in backlog if x.get("status") == "待核实"])
    parts = [
        "- 已核实条目：**%d**" % len(entries),
        "- 其中官方 CLI：**%d**｜社区实现：**%d**｜待核实：**%d**"
        % (counts.get("official", 0), counts.get("community", 0), counts.get("unverified", 0)),
        "- 待排查候选：**%d**（其中待核实线索 %d）" % (todo + pending, pending),
        "- 最后更新：%s" % (max([e["verified_at"] for e in entries]) if entries else "-"),
    ]
    return "\n".join(parts)


def build_index(entries):
    lines = ["| 平台 | 命令 | 类别 | 厂商 | 状态 | 说明 | 来源 |", "| --- | --- | --- | --- | --- | --- | --- |"]
    ordered = sorted(
        entries,
        key=lambda e: (CATEGORY_ORDER.index(e["category"]), e["official"] != "official", e["name"]),
    )
    for e in ordered:
        source = "[文档](%s)" % e["docs"]
        if e.get("repo") and e["repo"] != e["docs"]:
            source += " · [仓库](%s)" % e["repo"]
        lines.append(
            "| %s | `%s` | %s | %s | %s | %s | %s |"
            % (
                cell(e["name"]),
                cell(e["cli"]),
                cell(e["category"]),
                cell(e["vendor"]),
                STATUS_LABEL[e["official"]],
                cell(e["summary"]),
                source,
            )
        )
    return "\n".join(lines)


def replace_block(text, begin, end, body):
    if begin not in text or end not in text:
        raise SystemExit("README 里找不到标记 %s / %s" % (begin, end))
    head, rest = text.split(begin, 1)
    _, tail = rest.split(end, 1)
    return head + begin + "\n" + body.strip() + "\n" + end + tail


def main():
    entries = load(REGISTRY).get("entries") or []
    backlog = load(BACKLOG).get("items") or []

    problems = validate(entries)
    if problems:
        for p in problems:
            print("[校验失败] " + p, file=sys.stderr)
        return 1

    with io.open(README, encoding="utf-8", newline="") as f:
        text = f.read()

    text = replace_block(text, STATS_BEGIN, STATS_END, build_stats(entries, backlog))
    text = replace_block(text, INDEX_BEGIN, INDEX_END, build_index(entries))

    if "--check" in sys.argv:
        print("校验通过：%d 条已核实，%d 条待排查" % (len(entries), len(backlog)))
        return 0

    with io.open(README, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("已更新 README.md：%d 条已核实，%d 条待排查" % (len(entries), len(backlog)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
