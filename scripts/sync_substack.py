"""Pull every post of the Research Rundown from Substack into this repository.

    python scripts/sync_substack.py            # fetch, write, rebuild indexes
    python scripts/sync_substack.py --check    # exit 1 if the archive is behind

The newsletter is published at varna.substack.com. This reads Substack's
public archive API, converts each post's HTML to Markdown, and writes one file
per post under `archive/`, then rebuilds the indexes. Everything in `archive/`
is generated: edit the newsletter on Substack, not here, and re-run.

Why this exists. The repository used to hold two hand-written "issues" that
did not match the editions they were named after, and linked to a Substack
address that has one post on it. An archive that is a copy of the source
cannot drift from it; an archive that is somebody's summary of the source
already has.

Standard library only, so it runs anywhere Python does.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

PUBLICATION = "https://varna.substack.com"
ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive"
# A browser User-Agent, with the project's contact in From. Substack refused
# the scheduled run with 403 while the same request from elsewhere succeeded;
# a self-describing User-Agent is the first thing a bot screen keys on. That
# this avoids the block from GitHub's runners is not yet verified: from the
# agent sandbox on 2026-10-19 both User-Agents returned 200.
UA = {
    "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"),
    "From": "SignalStack sync (github.com/Varnasr/SignalStack)",
    "Accept": "application/json",
}

# A final fetch failure exits 2, so it is distinct from --check reporting that
# the archive is behind (exit 1).
FETCH_FAILED = 2
PAGE_CAP = 40

# Substack answered the scheduled run on 2 October 2026 with 403 Forbidden on
# the archive endpoint, while the same request from elsewhere returned the full
# list. A 403, 429 or 5xx from here is therefore retried with a growing wait
# before the run is allowed to fail, and the final error names the URL.
RETRY_STATUSES = {403, 429, 500, 502, 503, 504}
RETRY_WAITS = (10, 30, 90)


def fetch_json(url: str):
    req = urllib.request.Request(url, headers=UA)
    for attempt, wait in enumerate((*RETRY_WAITS, None), start=1):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code not in RETRY_STATUSES or wait is None:
                print(f"Substack returned HTTP {e.code} for {url} "
                      f"after {attempt} attempt(s)", file=sys.stderr)
                raise SystemExit(FETCH_FAILED) from e
            print(f"HTTP {e.code} from {url}; retrying in {wait}s", file=sys.stderr)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            # DNS failure, timeout, connection reset: the same retries, and the
            # same one-line ending instead of a traceback.
            reason = getattr(e, "reason", e)
            if wait is None:
                print(f"Could not reach {url} after {attempt} attempt(s): {reason}",
                      file=sys.stderr)
                raise SystemExit(FETCH_FAILED) from e
            print(f"network error for {url} ({reason}); retrying in {wait}s", file=sys.stderr)
        time.sleep(wait)


def list_posts() -> list[dict]:
    """Every post, newest first. Since November 2026 the archive endpoint answers
    HTTP 400 to `offset` and to a `limit` above 25, and returns an object with
    `posts` and `nextCursor` where it used to return a bare list. Pages are
    followed by cursor until none is given. The earlier endpoint also returned
    short pages that were not the last, so a short page does not end the
    listing, and pages can overlap, so posts are kept once by id, falling back to
    slug. A bare list is still accepted, in case Substack reverts."""
    out, seen, cursor = [], set(), None
    for _ in range(PAGE_CAP):
        url = f"{PUBLICATION}/api/v1/archive?limit=25"
        if cursor:
            url += f"&cursor={urllib.parse.quote(cursor)}"
        data = fetch_json(url)
        page = data if isinstance(data, list) else data.get("posts", [])
        cursor = None if isinstance(data, list) else data.get("nextCursor")
        for post in page:
            key = post.get("id") or post.get("slug")
            if key in seen:
                continue
            seen.add(key)
            out.append(post)
        if not page or not cursor:
            break
    else:
        print(f"stopped after {PAGE_CAP} pages; the listing may be incomplete", file=sys.stderr)
    return out


SERIES = [
    # (type, one, several): the newsletter's series, in the order the home page
    # names them. classify() decides which one a post belongs to by its title.
    ("edition", "main edition", "main editions"),
    ("daily", "daily", "dailies"),
    ("friday findings", "Friday Findings", "Friday Findings"),
    ("methods monday", "Methods Monday", "Methods Mondays"),
    ("good reads", "Good Reads essay", "Good Reads essays"),
    ("brief", "methods brief", "methods briefs"),
    ("special", "holiday special", "holiday specials"),
    ("other", "other post", "other posts"),
]


def classify(title: str) -> str:
    """Which series a post belongs to. Friday Findings and the holiday
    specials carry "Research Rundown" in their titles, so they are matched
    before the main edition."""
    t = title.lower()
    for name in ("friday findings", "methods monday", "good reads", "daily", "brief", "special"):
        if name in t:
            return name
    if "research rundown" in t:
        return "edition"
    return "other"


class _ToMarkdown(HTMLParser):
    """Substack post HTML to Markdown. Covers what Substack actually emits:
    headings, paragraphs, lists, blockquotes, links, emphasis, images,
    horizontal rules, and its button/embed wrappers, which become links."""

    BLOCK = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li",
             "blockquote", "hr", "div", "figure", "figcaption", "pre"}
    # Elements with no end tag. They must never go on the tag stack: an
    # <img> or <br> left there once meant a list item's "li" was never popped,
    # so every later paragraph in the post was joined onto one line.
    VOID = {"br", "img", "hr", "input", "meta", "link", "source", "wbr", "col", "embed"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.stack: list[str] = []
        self.list_stack: list[tuple[str, int]] = []
        self.href: str | None = None
        self.skip = 0

    def _emit(self, s: str):
        self.out.append(s)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class", "") or ""
        if tag in ("script", "style", "svg", "button"):
            self.skip += 1
            return
        if self.skip:
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._emit("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "p":
            # A paragraph inside a list item is the item's text; a blank line
            # there breaks the list into a bare marker and a paragraph. A
            # paragraph inside a blockquote starts a new quoted line.
            if "li" in self.stack:
                self._emit(" ")
            elif "blockquote" in self.stack:
                self._emit("" if self.out and self.out[-1] == "\n\n> " else "\n>\n> ")
            else:
                self._emit("\n\n")
        elif tag == "br":
            self._emit("  \n")
        elif tag == "hr":
            self._emit("\n\n---\n\n")
        elif tag in ("ul", "ol"):
            self.list_stack.append((tag, 0))
            self._emit("\n")
        elif tag == "li":
            kind, n = self.list_stack[-1] if self.list_stack else ("ul", 0)
            if self.list_stack:
                self.list_stack[-1] = (kind, n + 1)
            indent = "  " * (len(self.list_stack) - 1)
            marker = f"{n + 1}." if kind == "ol" else "-"
            self._emit(f"\n{indent}{marker} ")
        elif tag == "blockquote":
            self._emit("\n\n> ")
        elif tag in ("strong", "b"):
            self._emit("**")
        elif tag in ("em", "i"):
            self._emit("*")
        elif tag == "code":
            self._emit("`")
        elif tag == "a":
            self.href = a.get("href")
            self._emit("[")
        elif tag == "img":
            src = a.get("src", "")
            alt = a.get("alt", "") or "image"
            if src:
                self._emit(f"![{alt}]({src})")
        elif tag == "figcaption":
            self._emit("\n*")
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg", "button"):
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag in self.stack:
            # pop to the matching open tag, discarding anything left unclosed
            while self.stack and self.stack[-1] != tag:
                self.stack.pop()
            self.stack.pop()
        if tag in ("strong", "b"):
            self._emit("**")
        elif tag in ("em", "i"):
            self._emit("*")
        elif tag == "code":
            self._emit("`")
        elif tag == "a":
            self._emit(f"]({self.href})" if self.href else "]")
            self.href = None
        elif tag in ("ul", "ol"):
            if self.list_stack:
                self.list_stack.pop()
            self._emit("\n")
        elif tag == "figcaption":
            self._emit("*\n")
        elif tag == "blockquote":
            self._emit("\n")

    def handle_data(self, data):
        if self.skip:
            return
        self._emit(re.sub(r"\s+", " ", data))

    def result(self) -> str:
        s = "".join(self.out)
        s = re.sub(r"[ \t]+\n", "\n", s)
        s = re.sub(r"\n{3,}", "\n\n", s)
        return s.strip() + "\n"


def to_markdown(body_html: str) -> str:
    p = _ToMarkdown()
    p.feed(body_html)
    return p.result()


def slug_filename(post: dict) -> str:
    return f"{post['post_date'][:10]}-{post['slug']}.md"


def render_post(post: dict, full: dict) -> tuple[Path, str]:
    kind = classify(post["title"])
    body = to_markdown(full.get("body_html") or "")
    fm = "\n".join([
        "---",
        f"title: {json.dumps(post['title'], ensure_ascii=False)}",
        f"date: {post['post_date'][:10]}",
        f"type: {kind}",
        f"url: {post['canonical_url']}",
        f"subtitle: {json.dumps(post.get('subtitle') or '', ensure_ascii=False)}",
        "source: varna.substack.com, fetched by scripts/sync_substack.py",
        "---",
    ])
    text = (f"{fm}\n\n# {post['title']}\n\n"
            f"*{post['post_date'][:10]}. Published at [{post['canonical_url']}]({post['canonical_url']}). "
            "This file is a generated copy; the Substack post is the original.*\n\n"
            + body)
    return ARCHIVE / slug_filename(post), text


def write_post(post: dict, full: dict) -> Path:
    path, text = render_post(post, full)
    ARCHIVE.mkdir(exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def archived_entries() -> list[dict]:
    """The posts already in archive/, read from their front matter, in the
    shape build_indexes() needs."""
    out = []
    for path in sorted(ARCHIVE.glob("*.md")):
        if path.name in ("README.md", "SECTIONS.md"):
            continue
        fm = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
        if not fm:
            continue
        meta = dict(line.split(": ", 1) for line in fm.group(1).splitlines() if ": " in line)
        try:
            title = json.loads(meta.get("title", '""'))
        except json.JSONDecodeError:
            title = meta.get("title", "")
        out.append({"title": title, "post_date": meta.get("date", ""), "file": path.name})
    return out


def headings(md: str) -> list[str]:
    return [m.group(2).strip() for m in re.finditer(r"^(#{2,4}) (.+)$", md, re.M)]


def long_month(iso: str) -> str:
    return date.fromisoformat(iso[:10]).strftime("%B %Y")


def summary(posts: list[dict]) -> str:
    """How many posts of each series, in words a reader can use."""
    n = {}
    for p in posts:
        n[classify(p["title"])] = n.get(classify(p["title"]), 0) + 1
    parts = [f"{n[k]} {one if n[k] == 1 else many}" for k, one, many in SERIES if n.get(k)]
    return ", ".join(parts[:-1]) + " and " + parts[-1] if len(parts) > 1 else parts[0]


def fill(path: Path, name: str, text: str) -> None:
    """Replace what stands between <!-- name --> and <!-- /name -->."""
    body = path.read_text(encoding="utf-8")
    pattern = re.compile(rf"(<!-- {name} -->).*?(<!-- /{name} -->)", re.S)
    body, hits = pattern.subn(lambda m: m.group(1) + text + m.group(2), body)
    if hits != 1:
        raise SystemExit(f"{path.name}: expected one <!-- {name} --> block, found {hits}")
    path.write_text(body, encoding="utf-8")


def fill_pages(posts: list[dict]) -> None:
    """Write the archive's size and newest posts into the README and the home
    page. posts is newest first."""
    span = f"{long_month(posts[-1]['post_date'])} to {long_month(posts[0]['post_date'])}"
    fill(ARCHIVE.parent / "README.md", "archive-count", f"All {len(posts)} posts, {span}")
    home = ARCHIVE.parent / "index.html"
    fill(home, "archive-total", f"{len(posts)}, newest first")
    fill(home, "archive-summary", f"{span}: {summary(posts)}.")

    def row(label: str, p: dict) -> str:
        day = date.fromisoformat(p["post_date"][:10])
        title = re.sub(r"^\W+", "", p["title"].strip())      # the house style has no emoji
        return (f'\n    <a class="row" href="archive/{p["file"][:-3]}.html">\n'
                f'      <span class="t"><b>{label}</b><span>{day.day} {day:%B %Y}</span></span>\n'
                f'      <span class="d">{html.escape(title, quote=False)}</span>\n    </a>\n    ')

    editions = [p for p in posts if classify(p["title"]) == "edition"]
    fill(home, "archive-latest", row("Latest post", posts[0]).rstrip(" ") + row("Latest main edition", editions[0])[1:])


def build_indexes(posts: list[dict]) -> None:
    """Index the union of the fetched posts and every file already archived,
    so a partial listing can never drop an archived post from the indexes."""
    entries = {slug_filename(p): {"title": p["title"], "post_date": p["post_date"],
                                  "file": slug_filename(p)} for p in posts}
    for e in archived_entries():
        entries.setdefault(e["file"], e)
    posts = sorted(entries.values(), key=lambda p: (p["post_date"], p["file"]), reverse=True)
    lines = ["# Archive", "",
             f"{len(posts)} posts from [varna.substack.com]({PUBLICATION}), newest first. "
             "Generated by `scripts/sync_substack.py`; do not edit by hand.", "",
             "| Date | Type | Title |", "|---|---|---|"]
    for p in posts:
        title = p["title"].strip().replace("|", "\\|")      # a pipe in a title breaks the table
        lines.append(f"| {p['post_date'][:10]} | {classify(p['title'])} | [{title}]({p['file']}) |")
    (ARCHIVE / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    fill_pages(posts)

    # Sections index: the recurring section headings across editions, so a
    # reader can follow "Research praxis" or "Researchers worth following"
    # through every issue without opening each one.
    by_section: dict[str, list[tuple[str, str, str]]] = {}
    for p in posts:
        md = (ARCHIVE / p["file"]).read_text(encoding="utf-8")
        for h in headings(md):
            key = re.sub(r"[^a-z ]", "", h.lower()).strip()
            for canon in RECURRING:
                if key.startswith(canon):
                    by_section.setdefault(canon, []).append((p["post_date"][:10], p["title"], p["file"]))
                    break
    lines = ["# Recurring sections", "",
             "Where each recurring section of the newsletter appears, by edition. "
             "Generated; do not edit by hand.", ""]
    for canon in RECURRING:
        hits = by_section.get(canon, [])
        if not hits:
            continue
        lines.append(f"## {canon.capitalize()}")
        lines.append("")
        for d, t, f in hits:
            lines.append(f"- {d}: [{t.strip()}]({f})")
        lines.append("")
    (ARCHIVE / "SECTIONS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


RECURRING = [
    "in this issue", "research praxis", "researchers worth following",
    "podcasts for the commute", "a small methods corner", "research history",
    "one book", "books", "one dataset to open", "disambiguation corner",
    "a visual detour", "documentary", "a south asia resource",
]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="exit 1 if the archive is behind Substack")
    ap.add_argument("--dry-run", action="store_true",
                    help="fetch everything and say which files would change; write nothing")
    args = ap.parse_args(argv)

    posts = list_posts()
    if args.check:
        missing = [p for p in posts if not (ARCHIVE / slug_filename(p)).exists()]
        print(f"{len(posts)} posts on Substack, {len(missing)} not archived")
        for p in missing:
            print("  ", p["post_date"][:10], p["title"])
        return 1 if missing else 0

    if args.dry_run:
        added, changed = [], []
        for p in posts:
            path, text = render_post(p, fetch_json(f"{PUBLICATION}/api/v1/posts/{p['slug']}"))
            if not path.exists():
                added.append(path.name)
            elif path.read_text(encoding="utf-8") != text:
                changed.append(path.name)
        print(f"dry run: {len(posts)} posts on Substack, {len(added)} would be added, "
              f"{len(changed)} would change; nothing written")
        for name in added:
            print("  add   ", name)
        for name in changed:
            print("  change", name)
        return 0

    written = []
    for p in posts:
        full = fetch_json(f"{PUBLICATION}/api/v1/posts/{p['slug']}")
        written.append(write_post(p, full))
    build_indexes(posts)
    print(f"archived {len(written)} posts to {ARCHIVE.relative_to(ROOT)}/ (checked {date.today()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
