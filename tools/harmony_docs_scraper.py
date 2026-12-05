#!/usr/bin/env python3
"""Scrape the Harmony documentation center (developer.huawei.com) into Markdown.

The doc center is an Angular SPA backed by these JSON endpoints:

    POST https://svc-drcn.developer.huawei.com/community/servlet/consumer/cn/documentPortal/getCenterFullCatalogTree
    POST https://svc-drcn.developer.huawei.com/community/servlet/consumer/cn/documentPortal/getCenterDocument

This script fetches the catalog tree once (cached), walks every leaf document,
downloads the HTML and converts it to Markdown.

Environment (uv):
    uv sync

Usage:
    uv run tools/harmony_docs_scraper.py                     # scrape everything (~17.7k docs)
    uv run tools/harmony_docs_scraper.py -s capabilities -s references
    uv run tools/harmony_docs_scraper.py --lang en -s release-notes
    uv run tools/harmony_docs_scraper.py --limit 100 --workers 8
    uv run tools/harmony_docs_scraper.py --list              # print sections and counts
    uv run tools/harmony_docs_scraper.py --refresh-catalog   # re-download catalog tree

Only the standard library is required (tqdm is optional, used for pretty progress).
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from pathlib import Path

# The documentPortal servlet path is always "cn" (see main.js: ruleURL("/cn/documentPortal/...")),
# also for the English site. The language is selected by the request payload, not the path.
API = "https://svc-drcn.developer.huawei.com/community/servlet/consumer/cn/documentPortal"
DOC_HOST = "https://developer.huawei.com"
CENTER_PREFIX = "doccenter"

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

# --------------------------------------------------------------------------- #
# HTTP
# --------------------------------------------------------------------------- #

_print_lock = threading.Lock()


def post_json(url: str, payload: dict, retries: int = 5, timeout: int = 60, lang: str = "cn") -> dict:
    data = json.dumps(payload).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/plain, */*",
        "User-Agent": UA,
        "Origin": DOC_HOST,
        "Referer": f"{DOC_HOST}/consumer/{lang}/doc/",
    }
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=data, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = resp.read()
            return json.loads(body.decode("utf-8"))
        except Exception as exc:  # noqa: BLE001 - retry on anything network-ish
            last = exc
            time.sleep(min(30, (2**attempt) + random.random()))
    raise RuntimeError(f"request failed after {retries} attempts: {url}: {last}")


# --------------------------------------------------------------------------- #
# Minimal HTML DOM + Markdown renderer
# --------------------------------------------------------------------------- #

VOID = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}
BLOCKISH = {
    "div", "section", "article", "main", "header", "footer", "figure",
    "figcaption", "dl", "dd", "dt", "tbody", "thead", "tfoot", "center",
    "html", "body", "form", "fieldset", "details", "summary", "nav", "aside",
}
INLINE_TAGS = {
    "a", "b", "strong", "i", "em", "code", "span", "font", "sub", "sup",
    "u", "s", "strike", "small", "big", "mark", "abbr", "cite", "q", "kbd",
    "samp", "var", "ins", "del", "img", "br", "time",
}


class Node:
    __slots__ = ("tag", "attrs", "children")

    def __init__(self, tag: str, attrs: dict | None = None):
        self.tag = tag
        self.attrs = attrs or {}
        self.children: list[Node | str] = []

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Node {self.tag} {len(self.children)}>"


class DomParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = Node("#root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, {k: (v if v is not None else "") for k, v in attrs})
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(
            Node(tag, {k: (v if v is not None else "") for k, v in attrs})
        )

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if data:
            self.stack[-1].children.append(data)


WS_RE = re.compile(r"[\s\u00a0\u3000]+")
HEADING_MARK_RE = re.compile(r"^\s*\[h[1-6]\]\s*", re.I)


def norm(text: str) -> str:
    return WS_RE.sub(" ", text).strip()


def raw_text(node: Node | str) -> str:
    if isinstance(node, str):
        return node
    if node.tag in ("script", "style"):
        return ""
    if node.tag == "br":
        return "\n"
    return "".join(raw_text(c) for c in node.children)


def has_block_children(node: Node) -> bool:
    for c in node.children:
        if isinstance(c, Node) and c.tag not in INLINE_TAGS:
            return True
    return False


def abs_url(url: str) -> str:
    url = url.strip()
    if url.startswith("/"):
        return DOC_HOST + url
    return url


def is_noise_image(src: str) -> bool:
    """Drop the little note/caution/notice icons that precede callout text."""
    base = src.rsplit("/", 1)[-1].split("?", 1)[0].lower()
    return base.startswith(("note_", "caution_", "notice_", "warning_", "tip_"))


class MarkdownRenderer:
    def __init__(self, source_url: str):
        self.source_url = source_url

    # -- inline ------------------------------------------------------------
    def inline(self, node: Node) -> str:
        parts: list[str] = []
        for ch in node.children:
            if isinstance(ch, str):
                parts.append(WS_RE.sub(" ", ch.replace("\n", " ")))
                continue
            tag = ch.tag
            if tag in ("script", "style", "head", "title"):
                continue
            if tag == "br":
                parts.append("  \n")
            elif tag in ("strong", "b"):
                t = self.inline(ch).strip().strip("*").strip()
                parts.append(f"**{t}**" if t else "")
            elif tag in ("em", "i"):
                t = self.inline(ch).strip().strip("*").strip()
                parts.append(f"*{t}*" if t else "")
            elif tag == "code":
                t = norm(raw_text(ch))
                if t:
                    fence = "``" if "`" in t else "`"
                    parts.append(f"{fence}{t}{fence}")
            elif tag == "a":
                t = self.inline(ch).strip()
                href = abs_url(ch.attrs.get("href", ""))
                if not t:
                    parts.append("")
                elif href:
                    parts.append(f"[{t}]({href})")
                else:
                    parts.append(t)
            elif tag == "img":
                src = abs_url(ch.attrs.get("src", ""))
                if src and not is_noise_image(src):
                    parts.append(f"![]({src})")
            else:
                parts.append(self.inline(ch))
        return "".join(parts)

    def inline_clean(self, node: Node) -> str:
        text = self.inline(node)
        text = text.replace("\u200b", "").replace("\ufeff", "")
        text = re.sub(r"[ \t]+", " ", text)
        return text.strip()

    # -- blocks ------------------------------------------------------------
    def blocks(self, node: Node) -> list[str]:
        out: list[str] = []
        for ch in node.children:
            if isinstance(ch, str):
                t = norm(ch.replace("\n", " "))
                if t:
                    out.append(t)
            else:
                out.extend(self.block(ch))
        return out

    def block(self, n: Node) -> list[str]:
        tag = n.tag
        if tag in ("script", "style", "head", "meta", "link", "title", "noscript"):
            return []

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            text = self.inline_clean(n)
            text = HEADING_MARK_RE.sub("", text)
            text = re.sub(r"^#+\s*", "", text)
            if not text:
                return []
            return ["#" * int(tag[1]) + " " + text]

        if tag == "p":
            text = self.inline_clean(n)
            return [text] if text else []

        if tag == "br":
            return []

        if tag in ("ul", "ol"):
            return self.render_list(n)

        if tag == "table":
            return self.render_table(n)

        if tag == "pre":
            code = raw_text(n)
            code = code.replace("\r\n", "\n").replace("\r", "\n").rstrip()
            if not code:
                return []
            # Avoid nested fences based on content
            fence = "```"
            while fence in code:
                fence += "`"
            return [f"{fence}\n{code}\n{fence}"]

        if tag == "blockquote":
            inner = self.blocks(n)
            return ["> " + line if line else ">" for line in "\n".join(inner).split("\n")]

        if tag == "hr":
            return ["---"]

        if tag == "img":
            src = abs_url(n.attrs.get("src", ""))
            alt = n.attrs.get("alt", "")
            if not src or is_noise_image(src):
                return []
            return [f"![{alt}]({src})"]

        if tag == "a":
            text = self.inline_clean(n)
            return [text] if text else []

        if tag == "table" or tag in ("thead", "tbody"):
            return self.blocks(n)

        if tag in ("code",):
            text = norm(raw_text(n))
            return [f"`{text}`"] if text else []

        if tag in ("dl", "dd", "dt"):
            if tag == "dt":
                text = self.inline_clean(n)
                return [f"**{text}**"] if text else []
            return self.blocks(n)

        if has_block_children(n):
            return self.blocks(n)

        text = self.inline_clean(n)
        return [text] if text else []

    def render_list(self, n: Node) -> list[str]:
        out: list[str] = []
        ordered = n.tag == "ol"
        index = 1
        for li in [c for c in n.children if isinstance(c, Node) and c.tag == "li"]:
            segments: list[str] = []
            pending = ""
            for ch in li.children:
                if isinstance(ch, str) or (isinstance(ch, Node) and ch.tag in INLINE_TAGS):
                    pending += self.inline(ch) if isinstance(ch, Node) else ch
                else:
                    if pending.strip():
                        segments.append(norm(pending))
                        pending = ""
                    segments.extend(self.block(ch))
            if pending.strip():
                segments.append(norm(pending))
            segments = [s for s in segments if s.strip()]
            if not segments:
                continue
            marker = f"{index}. " if ordered else "- "
            out.append(marker + segments[0].strip())
            for extra in segments[1:]:
                for line in extra.split("\n"):
                    out.append("  " + line)
            index += 1
        return ["\n".join(out)] if out else []

    def render_table(self, n: Node) -> list[str]:
        rows: list[list[str]] = []
        header_flags: list[bool] = []

        def collect(tr: Node):
            cells = [c for c in tr.children if isinstance(c, Node) and c.tag in ("td", "th")]
            if not cells:
                return
            is_header = all(c.tag == "th" for c in cells)
            values = []
            for c in cells:
                text = self.inline_clean(c)
                text = text.replace("|", "\\|").replace("\n", " ").strip()
                values.append(text)
            rows.append(values)
            header_flags.append(is_header)

        def walk(node: Node):
            for c in node.children:
                if isinstance(c, Node):
                    if c.tag == "tr":
                        collect(c)
                    elif c.tag in ("thead", "tbody", "tfoot", "table"):
                        walk(c)

        walk(n)
        if not rows:
            return []

        ncols = max(len(r) for r in rows)
        rows = [r + [""] * (ncols - len(r)) for r in rows]

        if header_flags and header_flags[0]:
            header, body = rows[0], rows[1:]
        else:
            header, body = [""] * ncols, rows

        lines = ["| " + " | ".join(header) + " |",
                 "| " + " | ".join(["---"] * ncols) + " |"]
        for r in body:
            lines.append("| " + " | ".join(r) + " |")
        return ["\n".join(lines)]


def html_to_markdown(html: str, source_url: str) -> str:
    parser = DomParser()
    parser.feed(html or "")
    parser.close()
    renderer = MarkdownRenderer(source_url)
    blocks = renderer.blocks(parser.root)

    lines: list[str] = []
    for block in blocks:
        block = block.strip("\n")
        if not block.strip():
            continue
        lines.append(block)
        lines.append("")
    text = "\n".join(lines)
    # collapse >2 blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


# --------------------------------------------------------------------------- #
# Catalog / document fetching
# --------------------------------------------------------------------------- #

def api_url(endpoint: str) -> str:
    return f"{API}/{endpoint}"


def fetch_catalog(lang: str, timeout: int = 120) -> dict:
    res = post_json(
        api_url("getCenterFullCatalogTree"),
        {"centerPrefix": CENTER_PREFIX, "language": lang},
        timeout=timeout,
        lang=lang,
    )
    if res.get("code") != 0:
        raise RuntimeError(f"catalog error: {res}")
    return res["value"]


def iter_leaves(tree: Node | dict, path: list[str]):
    """Yield (node, path) for every leaf doc node."""
    if tree.get("isLeaf"):
        yield tree, path
    for child in tree.get("children") or []:
        yield from iter_leaves(child, path + [tree.get("nodeName", "")])


def page_url(lang: str, alias: str, file_name: str, is_api: bool) -> str:
    suffix = f"/{alias}/api/{file_name}" if is_api else f"/{alias}/{file_name}"
    return f"{DOC_HOST}/consumer/{lang}/doc/{CENTER_PREFIX}-{suffix.lstrip('/')}"


BAD_CHARS = re.compile(r'[\\/:*?"<>|\r\n\t]')


def safe_name(name: str, fallback: str = "untitled", limit: int = 80) -> str:
    name = name.replace("\u200b", "").strip()
    name = BAD_CHARS.sub("_", name)
    name = re.sub(r"\s+", " ", name).strip(" .")
    if not name:
        name = fallback
    # cut on a character boundary so the UTF-8 encoded name stays under `limit` bytes
    encoded = name.encode("utf-8")
    if len(encoded) > limit:
        name = encoded[:limit].decode("utf-8", "ignore").rstrip(" .")
    return name or fallback


def build_tasks(catalog: dict, lang: str) -> list[dict]:
    tasks: list[dict] = []
    for l1 in catalog["centerNodeList"]:
        for l2 in l1.get("children") or []:
            alias = l2.get("nodeAlias") or ""
            is_api = bool(l2.get("hasApi"))
            for subtree in l2.get("catalogTreeList") or []:
                for leaf, path in iter_leaves(subtree, []):
                    file_name = leaf.get("relateDocument") or ""
                    if not file_name:
                        continue
                    tasks.append({
                        "l1": l1.get("nodeName", ""),
                        "l2": l2.get("nodeName", ""),
                        "alias": alias,
                        "isApi": is_api,
                        "fileName": file_name,
                        "title": leaf.get("nodeName", ""),
                        "path": path,
                    })
    return tasks


def output_path(out_dir: Path, task: dict) -> Path:
    parts = [safe_name(task["l1"], "section"), safe_name(task["l2"], "section")]
    parts += [safe_name(p, "node") for p in task["path"] if p]
    base = f"{safe_name(task['title'], 'doc', 100)}--{safe_name(task['fileName'], 'doc', 80)}"
    encoded = base.encode("utf-8")
    if len(encoded) > 200:
        base = encoded[:200].decode("utf-8", "ignore").rstrip(" .")
    return out_dir / Path(*parts) / (base + ".md")


def fetch_document(lang: str, task: dict) -> dict:
    payload = {
        "centerPrefix": CENTER_PREFIX,
        "language": lang,
        "level2NodeAlias": task["alias"],
        "isApi": 1 if task["isApi"] else 0,
        "fileName": task["fileName"],
    }
    return post_json(api_url("getCenterDocument"), payload, lang=lang)


def doc_markdown(doc: dict, lang: str, task: dict) -> str:
    url = page_url(lang, task["alias"], task["fileName"], task["isApi"])
    title = doc.get("title") or task["title"]
    content = doc.get("content") or {}
    html = content.get("content") if isinstance(content, dict) else str(content)

    body = html_to_markdown(html or "", url)

    section = " > ".join(x for x in [task["l1"], task["l2"]] + task["path"] if x)
    fm = [
        "---",
        f'title: "{str(title).replace(chr(34), chr(39))}"',
        f"source: {url}",
        f"fileName: {task['fileName']}",
        f"lang: {lang}",
        f'section: "{section.replace(chr(34), chr(39))}"',
        f'updated: "{doc.get("updatedDate", "")}"',
        "---",
        "",
    ]
    return "\n".join(fm) + body


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #

def load_or_fetch_catalog(args, catalog_path: Path) -> dict:
    if catalog_path.exists() and not args.refresh_catalog:
        try:
            return json.loads(catalog_path.read_text("utf-8"))
        except Exception:
            pass
    print(f"[catalog] fetching {args.lang} catalog ...", flush=True)
    catalog = fetch_catalog(args.lang)
    catalog_path.write_text(json.dumps(catalog, ensure_ascii=False), "utf-8")
    print(f"[catalog] saved {catalog_path} ({catalog_path.stat().st_size/1e6:.1f} MB)", flush=True)
    return catalog


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lang", default="cn", help="doc language: cn (default), en, ru")
    ap.add_argument("-o", "--out", default=".", help="output directory (default: current directory)")
    ap.add_argument("-s", "--section", action="append", default=[], help="level-2 alias, e.g. capabilities (repeatable)")
    ap.add_argument("--limit", type=int, default=0, help="max number of documents")
    ap.add_argument("--offset", type=int, default=0, help="skip first N documents")
    ap.add_argument("--workers", type=int, default=12, help="parallel downloads (default 12)")
    ap.add_argument("--delay", type=float, default=0.0, help="extra delay per request in seconds")
    ap.add_argument("--force", action="store_true", help="re-download existing files")
    ap.add_argument("--refresh-catalog", action="store_true", help="re-download catalog tree")
    ap.add_argument("--keep-html", action="store_true", help="also save raw HTML next to markdown")
    ap.add_argument("--list", action="store_true", help="list sections and document counts, then exit")
    ap.add_argument("--quiet", action="store_true", help="less output")
    args = ap.parse_args()

    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    meta_dir = out_dir / ".meta"
    meta_dir.mkdir(parents=True, exist_ok=True)
    # cache/manifest files are per language so cn and en scrapes never clobber each other
    catalog_path = meta_dir / f"catalog.{args.lang}.json"

    catalog = load_or_fetch_catalog(args, catalog_path)
    tasks = build_tasks(catalog, args.lang)

    sections: dict[str, int] = {}
    for t in tasks:
        sections[f"{t['alias']}  ({t['l1']} / {t['l2']})"] = sections.get(f"{t['alias']}  ({t['l1']} / {t['l2']})", 0) + 1

    if args.list:
        for name, count in sorted(sections.items(), key=lambda kv: -kv[1]):
            print(f"{count:6d}  {name}")
        print(f"{len(tasks):6d}  TOTAL")
        return 0

    if args.section:
        wanted = set(args.section)
        tasks = [t for t in tasks if t["alias"] in wanted]
        if not tasks:
            print(f"no documents matched sections {sorted(wanted)}", file=sys.stderr)
            return 1

    if args.offset:
        tasks = tasks[args.offset:]
    if args.limit:
        tasks = tasks[: args.limit]

    manifest_path = meta_dir / f"manifest.{args.lang}.jsonl"
    failed_path = meta_dir / f"failed.{args.lang}.txt"
    manifest_lock = threading.Lock()

    todo: list[dict] = []
    for t in tasks:
        t["out"] = str(output_path(out_dir, t))
        if args.force or not Path(t["out"]).exists():
            todo.append(t)

    print(
        f"[plan] {len(tasks)} doc(s) selected, {len(tasks)-len(todo)} already present, "
        f"{len(todo)} to download -> {out_dir}",
        flush=True,
    )
    if not todo:
        return 0

    try:
        from tqdm import tqdm  # type: ignore
    except Exception:
        tqdm = None

    bar = tqdm(total=len(todo), unit="doc", disable=args.quiet) if tqdm else None
    done = 0
    failures = 0
    started = time.time()

    def work(task: dict) -> tuple[dict, bool, str]:
        try:
            res = fetch_document(args.lang, task)
            if res.get("code") != 0:
                return task, False, f"api code {res.get('code')}: {res.get('message')}"
            doc = res.get("value") or {}
            md = doc_markdown(doc, args.lang, task)
            dest = Path(task["out"])
            dest.parent.mkdir(parents=True, exist_ok=True)
            tmp = dest.with_suffix(".md.part")
            tmp.write_text(md, "utf-8")
            os.replace(tmp, dest)

            if args.keep_html:
                content = doc.get("content") or {}
                html = content.get("content") if isinstance(content, dict) else ""
                hp = dest.with_suffix(".html")
                hp.write_text(html or "", "utf-8")

            record = {
                "title": doc.get("title") or task["title"],
                "fileName": task["fileName"],
                "alias": task["alias"],
                "isApi": task["isApi"],
                "lang": args.lang,
                "section": " > ".join(x for x in [task["l1"], task["l2"]] + task["path"] if x),
                "updated": doc.get("updatedDate", ""),
                "source": page_url(args.lang, task["alias"], task["fileName"], task["isApi"]),
                "file": task["out"],
            }
            with manifest_lock:
                with manifest_path.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(record, ensure_ascii=False) + "\n")
            return task, True, ""
        except Exception as exc:  # noqa: BLE001
            return task, False, str(exc)

    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = {}
        for t in todo:
            if args.delay:
                time.sleep(args.delay)
            futures[pool.submit(work, t)] = t

        for fut in as_completed(futures):
            task, ok, err = fut.result()
            done += 1
            if not ok:
                failures += 1
                with manifest_lock:
                    with failed_path.open("a", encoding="utf-8") as fh:
                        fh.write(f"{task['out']}\t{task['alias']}\t{task['fileName']}\t{err}\n")
                if not args.quiet:
                    print(f"[fail] {task['fileName']}: {err}", file=sys.stderr)
            if bar:
                bar.update(1)
                bar.set_postfix(fail=failures)
            elif done % 50 == 0:
                print(f"[progress] {done}/{len(todo)} ({failures} failed)", flush=True)

    if bar:
        bar.close()

    elapsed = time.time() - started
    print(f"[done] downloaded {len(todo)-failures}, failed {failures}, {elapsed/60:.1f} min", flush=True)

    return 0 if failures == 0 else 2



if __name__ == "__main__":
    raise SystemExit(main())
