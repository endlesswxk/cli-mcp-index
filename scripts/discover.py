# -*- coding: utf-8 -*-
"""发现尚未收录的官方 MCP / CLI 线索，写入 data/backlog.yaml（status: 待核实）。

思路：用 data/watchlist.yaml 里的观察名单，扫描两个权威来源并只保留厂商自有的信号：
  1. 官方 MCP Registry（registry.modelcontextprotocol.io）：
     只收命名空间为厂商域名反向写法（如 com.notion/*）或 io.github.<官方组织>/*
     的条目，自动排除社区提交与第三方聚合。
  2. GitHub 官方组织仓库（需要 GITHUB_TOKEN 或 GH_TOKEN）：
     只收 watchlist 指定组织下、仓库名含 cli / mcp 或命中 repo_aliases 的非 fork/非归档仓库。

用法：
  python scripts/discover.py                # 干跑，只打印候选
  python scripts/discover.py --apply        # 合并进 data/backlog.yaml（保留已有条目，自动去重）
  python scripts/discover.py --source registry
  python scripts/discover.py --apply --source registry,github

注意：本脚本只产生「待核实」线索，绝不直接改 data/registry.yaml。
核实完成后按 docs/采集规范.md 写进 registry.yaml，并从 backlog 删除对应条目。
"""
from __future__ import print_function

import argparse
import io
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, "data", "registry.yaml")
BACKLOG = os.path.join(ROOT, "data", "backlog.yaml")
WATCHLIST = os.path.join(ROOT, "data", "watchlist.yaml")

REG_API = "https://registry.modelcontextprotocol.io/v0/servers"
UA = "cli-mcp-index-discover/1.0"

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

REPO_CLI_MCP_RE = re.compile(r"(?:^|[-_.])(cli|mcp)(?:[-_.]|$)")
REPO_NOISE_RE = re.compile(r"(?:^|[-_.])(demo|sample|example|template|test|tests|action|setup|community|unofficial|plugin)(?:[-_.]|$)", re.I)

DEFAULT_HEADER = """# 待排查候选 —— 只有线索，还没核实
# 排查方法见 docs/采集规范.md 的「核实清单」
# status: todo（待排查）| 待核实（有传闻）| api-only（只有 API 无 CLI，不值得进主表）
# docs: 官方文档入口，方便直接取用；条目本身尚未核实，用前先确认页面内容
# 由 scripts/discover.py 自动发现并追加的条目 status 为 待核实，核实后移入 data/registry.yaml"""


def load_yaml(path):
    with io.open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def norm(text):
    return re.sub(r"[^a-z0-9]+", "", (text or "").lower())


def host_of(url):
    try:
        h = urllib.parse.urlsplit(str(url)).hostname or ""
        return h.lower().lstrip("www.")
    except Exception:
        return ""


def url_org(url):
    """从 GitHub / GitLab URL 里取组织名（小写）。"""
    try:
        parts = urllib.parse.urlsplit(str(url))
        host = (parts.hostname or "").lower()
        segs = [s for s in parts.path.split("/") if s]
        if (host == "github.com" or host.endswith(".github.com") or host == "gitlab.com"
                or host.endswith(".gitlab.com")) and len(segs) >= 2:
            return segs[0].lower()
    except Exception:
        pass
    return ""


def domain_matches(host, domains):
    for d in domains or []:
        d = str(d).lower().lstrip("www.")
        if host == d or host.endswith("." + d):
            return True
    return False


def collect_existing_coverage(entries, backlog):
    urls = []
    names = set()
    for e in entries or []:
        for field in ("docs", "repo", "mcp"):
            if e.get(field):
                urls.append(e[field])
        for field in ("name", "vendor", "id"):
            if e.get(field):
                names.add(norm(e[field]))
    for x in backlog or []:
        if x.get("docs"):
            urls.append(x["docs"])
        if x.get("name"):
            names.add(norm(x["name"]))
    hosts = [host_of(u) for u in urls if host_of(u)]
    orgs = set(url_org(u) for u in urls if url_org(u))
    return {"names": names, "hosts": hosts, "orgs": orgs}


def item_covered(item, coverage):
    if norm(item.get("name")) in coverage["names"]:
        return True
    domains = item.get("domains") or []
    for h in coverage["hosts"]:
        if domain_matches(h, domains):
            return True
    for org in item.get("github") or []:
        if str(org).lower() in coverage["orgs"]:
            return True
    return False


def fetch_json(url, headers=None, timeout=20, retries=1):
    h = {"User-Agent": UA, "Accept": "application/json"}
    if headers:
        h.update(headers)
    last_exc = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError:
            raise
        except Exception as ex:
            last_exc = ex
            if attempt < retries:
                continue
    raise last_exc


def reverse_domain(domain):
    return ".".join(reversed(str(domain).lower().lstrip("www.").split(".")))


def namespace_matches(ns, item):
    ns_l = ns.lower()
    for d in item.get("domains") or []:
        rd = reverse_domain(d)
        if ns_l == rd or ns_l.startswith(rd + "."):
            return True
    for org in item.get("github") or []:
        if ns_l.startswith("io.github.%s/" % str(org).lower()):
            return True
    return False


def registry_lookup(item, timeout):
    query = item.get("query") or item.get("name") or ""
    url = REG_API + "?" + urllib.parse.urlencode({"search": query, "limit": 50})
    data = fetch_json(url, timeout=timeout)
    matches = {}
    for wrapper in data.get("servers") or []:
        server = wrapper.get("server") or {}
        meta = (wrapper.get("_meta") or {}).get("io.modelcontextprotocol.registry/official") or {}
        if meta.get("status") and meta.get("status") != "active":
            continue
        if meta.get("isLatest") is False:
            continue
        name = server.get("name") or ""
        if not name or not namespace_matches(name, item):
            continue
        if name in matches:
            continue
        matches[name] = server
    return matches


def github_search_queries(todo_items):
    """把 GitHub 官方组织打包成批量搜索查询（多个 org: 限定符是 OR 关系）。

    这样全部观察名单只需要 ~20 次 Search API 调用，远低于认证后 30 次/分钟的限额。
    """
    orgs = []
    seen_org = set()
    for item in todo_items:
        for org in item.get("github") or []:
            key = str(org).lower()
            if key and key not in seen_org:
                seen_org.add(key)
                orgs.append(str(org))
    queries = []
    chunk = []
    chunk_len = 0
    for org in orgs:
        token = "org:%s" % org
        if chunk and (len(chunk) >= 12 or chunk_len + len(token) + 1 > 180):
            queries.extend(add_terms(chunk))
            chunk, chunk_len = [], 0
        chunk.append(token)
        chunk_len += len(token) + 1
    if chunk:
        queries.extend(add_terms(chunk))
    # 不含 cli/mcp 字样的官方 CLI 仓库（如 doctl、terraform、B2_Command_Line_Tool）单独按别名查
    seen_alias = set()
    for item in todo_items:
        for alias in item.get("repo_aliases") or []:
            alias_l = str(alias).lower()
            for org in item.get("github") or []:
                key = (str(org).lower(), alias_l)
                if key in seen_alias:
                    continue
                seen_alias.add(key)
                queries.append("org:%s %s in:name" % (org, alias))
    return queries


def add_terms(org_tokens):
    prefix = " ".join(org_tokens)
    return ["%s mcp in:name" % prefix, "%s cli in:name" % prefix]


def github_search_all(todo_items, token, timeout):
    """批量搜索并归类到 watchlist 条目，返回 {name: [repo, ...]}。"""
    results = {item["name"]: [] for item in todo_items}
    if not token:
        return results

    org_to_items = {}
    for item in todo_items:
        for org in item.get("github") or []:
            org_to_items.setdefault(str(org).lower(), []).append(item)

    headers = {
        "Authorization": "Bearer %s" % token,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    seen_repos = set()
    queries = github_search_queries(todo_items)
    for q in queries:
        url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode({
            "q": q, "per_page": 100,
        })
        try:
            data = fetch_json(url, headers=headers, timeout=timeout)
        except urllib.error.HTTPError as ex:
            msg = ""
            try:
                msg = json.loads(ex.read().decode("utf-8")).get("message", "")
            except Exception:
                pass
            print("[warn] GitHub search HTTP %s: %s（查询：%s）" % (ex.code, msg, q), file=sys.stderr)
            if ex.code in (403, 429):
                break
            continue
        except Exception as ex:
            print("[warn] GitHub search: %s（查询：%s）" % (ex, q), file=sys.stderr)
            continue
        for repo in data.get("items") or []:
            if repo.get("fork") or repo.get("archived"):
                continue
            full_name = repo.get("full_name") or ""
            if not full_name or full_name.lower() in seen_repos:
                continue
            owner = full_name.split("/", 1)[0].lower()
            repo_name = (repo.get("name") or "").lower()
            desc = (repo.get("description") or "").lower()
            if REPO_NOISE_RE.search(repo_name) or re.search(r"\bunofficial\b", desc):
                continue
            matched = False
            for item in org_to_items.get(owner, []):
                aliases = set(str(a).lower() for a in (item.get("repo_aliases") or []))
                if not (REPO_CLI_MCP_RE.search(repo_name) or repo_name in aliases):
                    continue
                tokens = item.get("repo_tokens") or []
                if tokens:
                    if not any(re.search(r"(?:^|[-_.])%s(?:[-_.]|$)" % re.escape(str(t).lower()), repo_name)
                               for t in tokens):
                        continue
                results[item["name"]].append({
                    "full_name": full_name,
                    "url": repo.get("html_url"),
                    "name": repo.get("name"),
                    "description": repo.get("description") or "",
                    "stars": repo.get("stargazers_count") or 0,
                })
                matched = True
            if matched:
                seen_repos.add(full_name.lower())
    for name in results:
        results[name].sort(key=lambda r: (-r["stars"], r["full_name"] or ""))
        results[name] = results[name][:4]  # 同一平台最多保留 4 个仓库
    return results


def truncate(text, n):
    text = re.sub(r"\s+", " ", (text or "")).strip()
    if len(text) <= n:
        return text
    return text[: n - 1].rstrip() + "…"


def build_candidate(item, reg_matches, gh_matches):
    reg_names = sorted(reg_matches.keys())
    parts = []
    docs = ""
    if reg_names:
        primary = reg_matches[reg_names[0]]
        desc = truncate(primary.get("description") or primary.get("title") or "", 70)
        part = "MCP Registry 官方命名空间 %s" % "、".join(reg_names[:3])
        if desc:
            part += "（%s）" % desc
        parts.append(part)
        for server in [reg_matches[n] for n in reg_names]:
            website = server.get("websiteUrl")
            repo = (server.get("repository") or {}).get("url")
            if website and str(website).startswith("http"):
                docs = docs or website
            if repo and str(repo).startswith("http"):
                docs = docs or repo
    if gh_matches:
        names = "、".join(r["full_name"] for r in gh_matches if r.get("full_name"))
        top_desc = truncate(gh_matches[0].get("description") or "", 50)
        part = "官方 GitHub 组织仓库 %s" % names
        if top_desc:
            part += "（%s）" % top_desc
        parts.append(part)
        if not docs:
            docs = gh_matches[0].get("url") or ""
    if not docs:
        docs = item.get("docs") or ""
    if not docs:
        return None
    hint = "；".join(parts) + "；待核实官方入口后补全 CLI/MCP 条目"
    return {
        "name": item.get("name"),
        "category": item.get("category"),
        "hint": hint,
        "docs": docs,
        "status": "待核实",
    }


def dump_backlog(items, header):
    header = (header or DEFAULT_HEADER).rstrip()
    if not items:
        return header + "\n\nitems: []\n"
    lines = [header, "", "items:"]
    for item in items:
        chunk = yaml.safe_dump([item], allow_unicode=True, sort_keys=False,
                               default_flow_style=False, width=1000).rstrip()
        for line in chunk.splitlines():
            lines.append("  " + line)
    return "\n".join(lines) + "\n"


def read_backlog_header():
    try:
        with io.open(BACKLOG, encoding="utf-8") as f:
            text = f.read()
    except IOError:
        return DEFAULT_HEADER
    marker = "\nitems:"
    if marker in text:
        return text.split(marker, 1)[0].rstrip()
    return DEFAULT_HEADER


def validate_categories(items):
    bad = [x.get("name") for x in items if x.get("category") not in CATEGORY_ORDER]
    return bad


def main():
    parser = argparse.ArgumentParser(description="发现未收录的官方 MCP / CLI 线索并写入 backlog")
    parser.add_argument("--apply", action="store_true", help="把候选合并写入 data/backlog.yaml（默认只干跑）")
    parser.add_argument("--source", default="registry,github", help="数据源，逗号分隔：registry,github")
    parser.add_argument("--timeout", type=int, default=20, help="单次 HTTP 请求超时秒数（默认 20）")
    args = parser.parse_args()

    sources = set(s.strip().lower() for s in args.source.split(",") if s.strip())
    unknowns = sources - {"registry", "github"}
    if unknowns:
        print("未知数据源：%s" % ",".join(sorted(unknowns)), file=sys.stderr)
        return 2

    registry = load_yaml(REGISTRY)
    backlog_doc = load_yaml(BACKLOG)
    watch_doc = load_yaml(WATCHLIST)
    entries = registry.get("entries") or []
    existing_backlog = backlog_doc.get("items") or []
    watch_items = watch_doc.get("items") or []

    bad_cat = validate_categories(watch_items)
    if bad_cat:
        print("watchlist 类别非法：%s" % "、".join(str(x) for x in bad_cat), file=sys.stderr)
        return 2

    coverage = collect_existing_coverage(entries, existing_backlog)

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    github_enabled = "github" in sources and bool(token)
    if "github" in sources and not token:
        print("[info] 未设置 GITHUB_TOKEN / GH_TOKEN，跳过 GitHub 组织扫描", file=sys.stderr)

    todo_items = [x for x in watch_items if not item_covered(x, coverage)]
    covered_count = len(watch_items) - len(todo_items)
    print("[info] watchlist %d 条，已被现有数据覆盖跳过 %d 条，待扫描 %d 条"
          % (len(watch_items), covered_count, len(todo_items)), file=sys.stderr)

    reg_results = {}
    if "registry" in sources:
        with ThreadPoolExecutor(max_workers=8) as pool:
            futures = {pool.submit(registry_lookup, item, args.timeout): item["name"] for item in todo_items}
            for fut, name in futures.items():
                try:
                    reg_results[name] = fut.result()
                except Exception as ex:
                    print("[warn] Registry %s: %s" % (name, ex), file=sys.stderr)
                    reg_results[name] = {}
        print("[info] 官方 MCP Registry 命中官方命名空间的平台：%d 条"
              % len([1 for v in reg_results.values() if v]), file=sys.stderr)

    gh_results = {}
    if github_enabled:
        gh_results = github_search_all(todo_items, token, args.timeout)
        print("[info] GitHub 官方组织命中 cli/mcp 仓库的平台：%d 条"
              % len([1 for v in gh_results.values() if v]), file=sys.stderr)

    candidates = []
    for item in todo_items:
        reg_matches = reg_results.get(item["name"], {}) if "registry" in sources else {}
        gh_matches = gh_results.get(item["name"], []) if github_enabled else []
        if not reg_matches and not gh_matches:
            continue
        cand = build_candidate(item, reg_matches, gh_matches)
        if cand:
            candidates.append(cand)

    print("[info] 生成候选 %d 条" % len(candidates))
    for c in candidates:
        print("- [%s] %s -> %s" % (c["category"], c["name"], c["hint"]))

    if not args.apply:
        print("[info] 干跑模式：未写入 data/backlog.yaml（加 --apply 写入）")
        return 0

    merged = list(existing_backlog)
    seen_names = set(norm(x.get("name")) for x in merged)
    seen_docs = set(str(x.get("docs") or "") for x in merged)
    added = 0
    for c in candidates:
        key_name = norm(c["name"])
        key_docs = str(c.get("docs") or "")
        if key_name in seen_names or key_docs in seen_docs:
            continue
        merged.append(c)
        seen_names.add(key_name)
        seen_docs.add(key_docs)
        added += 1
    merged.sort(key=lambda x: (CATEGORY_ORDER.index(x["category"]), str(x.get("name") or "")))

    header = read_backlog_header()
    with io.open(BACKLOG, "w", encoding="utf-8", newline="\n") as f:
        f.write(dump_backlog(merged, header))
    print("[done] 新增 %d 条进 data/backlog.yaml（当前共 %d 条待排查）" % (added, len(merged)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
