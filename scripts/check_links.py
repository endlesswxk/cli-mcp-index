# -*- coding: utf-8 -*-
"""检查登记册里的链接是否可用、且内容确实对得上该平台。

判定结果：
  ok          —— 2xx，且页面文本里能找到平台名/命令名/厂商名（说明是"对的页面"）
  weak        —— 2xx，但文本里找不到任何关键词（可能被重定向到首页）
  shell       —— 2xx，但正文极短（前端渲染的壳页面，无法判断内容）
  blocked     —— 401/403/429 等反爬拦截，需要人工看一眼
  unreachable —— 超时 / DNS / TLS 失败（网络或地域问题，重试一次后仍失败），只告警
  broken      —— 404/410/5xx 等确定性失效（真挂了）

用法：
  python scripts/check_links.py                       # 全部检查，broken 才非零退出
  python scripts/check_links.py --only registry       # 只查已核实条目
  python scripts/check_links.py --only backlog --warn-only   # 待排查条目只报警不拦
选项：
  --timeout 秒  --jobs 并发数  --limit N（调试用）  --json-out 报告路径
  --strict-network：把 unreachable 也算失败（排查自家网络时用）
"""
from __future__ import print_function

import argparse
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, "data", "registry.yaml")
BACKLOG = os.path.join(ROOT, "data", "backlog.yaml")

UA = "Mozilla/5.0 (compatible; cli-mcp-index-link-check/1.0)"
MAX_BYTES = 300 * 1024
BLOCKED_STATUS = {401, 403, 405, 406, 429, 451, 999}
SHELL_TEXT_LIMIT = 200


def norm(text):
    """小写并只保留字母数字与中日韩字符，用于宽松匹配。"""
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", str(text).lower())


def keywords(entry):
    """返回 (长关键词集合, 短词列表)。长词做包含匹配，短词做词边界匹配。"""
    raw = [entry.get("name"), entry.get("cli"), entry.get("vendor"), entry.get("id")]
    long_kw, short_kw = set(), set()
    for value in raw:
        if not value:
            continue
        for token in re.split(r"[^0-9A-Za-z\u4e00-\u9fff]+", str(value)):
            if not token:
                continue
            if len(token) >= 3:
                long_kw.add(norm(token))
            elif len(token) == 2:
                if token.isascii():
                    short_kw.add(token.lower())
                else:
                    # 中文两字词没有词边界，用包含匹配
                    long_kw.add(norm(token))
    return long_kw, short_kw


def strip_tags(html):
    text = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", html)
    text = re.sub(r"(?s)<[^>]+>", " ", text)
    text = re.sub(r"&nbsp;?", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def page_meta(html):
    """取 <title> 与 meta content，应对前端渲染的文档站（正文抓不到但标题里有平台名）。"""
    parts = []
    title = re.search(r"(?is)<title[^>]*>(.*?)</title>", html)
    if title:
        parts.append(strip_tags(title.group(1)))
    for value in re.findall(r"(?is)<meta[^>]+content=[\"']([^\"']{0,300})[\"']", html):
        parts.append(value)
    return " ".join(parts)


def fetch(url, timeout, depth=0, attempt=0):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": UA,
            "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            "Accept-Encoding": "identity",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read(MAX_BYTES)
            ctype = resp.headers.get("Content-Type", "") or ""
            charset = resp.headers.get_content_charset() or "utf-8"
            return resp.status, resp.geturl(), ctype, raw, charset, None
    except urllib.error.HTTPError as exc:
        # urllib 在部分 Python 版本不跟随 308，手动跟一层
        location = exc.headers.get("Location") if exc.headers else None
        if exc.code in (307, 308) and location and depth < 5:
            return fetch(urllib.parse.urljoin(url, location), timeout, depth + 1, attempt)
        raw = b""
        try:
            raw = exc.read(MAX_BYTES)
        except Exception:
            pass
        ctype = (exc.headers.get("Content-Type", "") if exc.headers else "") or ""
        return exc.code, url, ctype, raw, "utf-8", str(exc.reason)
    except Exception as exc:  # URLError / socket.timeout / ssl 等
        if attempt < 1:  # 网络类问题重试一次，避免偶发抖动误判
            time.sleep(1)
            return fetch(url, timeout, depth, attempt + 1)
        return None, url, "", b"", "utf-8", "%s: %s" % (type(exc).__name__, exc)


def judge(entry, url, status, final_url, ctype, raw, charset, error):
    row = {
        "name": entry.get("name"),
        "url": url,
        "final_url": final_url,
        "http": status,
        "verdict": "",
        "detail": "",
        "check": entry.get("check") or "strict",
    }
    if status is None:
        row["verdict"] = "unreachable"
        row["detail"] = "%s（网络/地域问题，非确定性失效）" % (error or "连接失败")
        return row
    if status in BLOCKED_STATUS:
        row["verdict"] = "blocked"
        row["detail"] = "HTTP %d（反爬/需登录），需人工确认" % status
        return row
    if status >= 400:
        row["verdict"] = "broken"
        row["detail"] = "HTTP %d %s" % (status, error or "")
        return row

    try:
        body = raw.decode(charset or "utf-8", errors="ignore")
    except LookupError:
        body = raw.decode("utf-8", errors="ignore")

    is_markup = "html" in ctype or "xml" in ctype or "json" in ctype or not ctype
    text = strip_tags(body) if is_markup else body

    long_kw, short_kw = keywords(entry)

    def match(haystack_text):
        haystack = norm(haystack_text)
        hits = sorted(k for k in long_kw if k and k in haystack)
        if not hits and short_kw:
            lowered = haystack_text.lower()
            hits = sorted(w for w in short_kw if re.search(r"\b%s\b" % re.escape(w), lowered))
        return hits

    if len(text) < SHELL_TEXT_LIMIT:
        # 正文太短：多半是前端渲染，退一步用 <title>/meta 判断内容是否对得上
        meta_hits = match(page_meta(body)) if is_markup else []
        if meta_hits:
            row["verdict"] = "ok"
            row["detail"] = "壳页，命中标题/描述关键词：%s" % "、".join(meta_hits[:3])
        else:
            row["verdict"] = "shell"
            row["detail"] = "正文仅 %d 字，疑前端渲染壳页，无法判断内容" % len(text)
        return row

    hits = match(text)
    if hits:
        row["verdict"] = "ok"
        row["detail"] = "命中关键词：%s" % "、".join(hits[:3])
    else:
        meta_hits = match(page_meta(body)) if is_markup else []
        if meta_hits:
            row["verdict"] = "ok"
            row["detail"] = "正文未命中，标题/描述命中：%s" % "、".join(meta_hits[:3])
        else:
            row["verdict"] = "weak"
            row["detail"] = "页面可访问但未出现平台名/命令名，可能是首页或被跳转"
    return row


def load_rows(scope):
    rows = []
    if scope in ("all", "registry"):
        data = yaml.safe_load(io.open(REGISTRY, encoding="utf-8")) or {}
        for entry in data.get("entries") or []:
            for field in ("docs", "repo"):
                if entry.get(field):
                    rows.append(("registry", entry, entry[field]))
    if scope in ("all", "backlog"):
        data = yaml.safe_load(io.open(BACKLOG, encoding="utf-8")) or {}
        for entry in data.get("items") or []:
            if entry.get("docs"):
                rows.append(("backlog", entry, entry["docs"]))
    # 去掉完全重复的 URL（同一个 docs 出现在多条里）
    seen, unique = set(), []
    for scope_name, entry, url in rows:
        if url in seen:
            continue
        seen.add(url)
        unique.append((scope_name, entry, url))
    return unique


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", choices=["all", "registry", "backlog"], default="all")
    ap.add_argument("--timeout", type=float, default=20.0)
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--limit", type=int, default=0, help="只检查前 N 条，调试用")
    ap.add_argument("--warn-only", action="store_true", help="broken 也只报警，不非零退出")
    ap.add_argument("--strict-network", action="store_true", help="把 unreachable（超时/DNS/TLS）也算失败")
    ap.add_argument("--json-out", default="")
    args = ap.parse_args()

    rows = load_rows(args.only)
    if args.limit:
        rows = rows[: args.limit]
    if not rows:
        print("没有需要检查的链接。")
        return 0

    results = []
    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        futures = {
            pool.submit(fetch, url, args.timeout): (scope, entry, url) for scope, entry, url in rows
        }
        for future in futures:
            scope, entry, url = futures[future]
            status, final_url, ctype, raw, charset, error = future.result()
            row = judge(entry, url, status, final_url, ctype, raw, charset, error)
            row["scope"] = scope
            results.append(row)

    order = {"broken": 0, "unreachable": 1, "blocked": 2, "weak": 3, "shell": 4, "ok": 5}
    results.sort(key=lambda r: (order.get(r["verdict"], 9), r["name"] or ""))

    counts = {}
    for row in results:
        counts[row["verdict"]] = counts.get(row["verdict"], 0) + 1

    downgraded = [r for r in results if r["verdict"] == "broken" and r["check"] == "warn"]
    for row in results:
        if row["verdict"] == "ok":
            continue
        if row in downgraded:
            print("[geo-warn] %s  %s\n        %s（该条 check: warn，不计入失败）" % (row["name"], row["url"], row["detail"]))
            continue
        print("[%s] %s  %s\n        %s" % (row["verdict"].upper(), row["name"], row["url"], row["detail"]))

    summary = (
        "检查 %d 条链接：ok %d｜weak %d｜shell %d｜blocked %d｜unreachable %d｜broken %d（降级 %d）"
        % (
            len(results),
            counts.get("ok", 0),
            counts.get("weak", 0),
            counts.get("shell", 0),
            counts.get("blocked", 0),
            counts.get("unreachable", 0),
            counts.get("broken", 0),
            len(downgraded),
        )
    )
    print("\n" + summary)

    if args.json_out:
        out = args.json_out if os.path.isabs(args.json_out) else os.path.join(ROOT, args.json_out)
        parent = os.path.dirname(out)
        if parent and not os.path.isdir(parent):
            os.makedirs(parent)
        with io.open(out, "w", encoding="utf-8") as f:
            f.write(json.dumps({"summary": counts, "rows": results}, ensure_ascii=False, indent=2))
        print("报告已写入 %s" % out)

    step_summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if step_summary:
        lines = ["## 链接检查（%s）" % args.only, "", summary, ""]
        bad = [r for r in results if r["verdict"] != "ok"]
        if bad:
            lines += ["| 结果 | 平台 | 链接 | 说明 |", "| --- | --- | --- | --- |"]
            for r in bad:
                lines.append(
                    "| %s | %s | %s | %s |"
                    % (r["verdict"], r["name"], r["url"], r["detail"].replace("|", "\\|"))
                )
        else:
            lines.append("全部通过。")
        with io.open(step_summary, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")

    if counts.get("broken") and not args.warn_only:
        hard_fail = [r for r in results if r["verdict"] == "broken" and r["check"] != "warn"]
        if args.strict_network:
            hard_fail += [r for r in results if r["verdict"] == "unreachable"]
        if hard_fail:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
