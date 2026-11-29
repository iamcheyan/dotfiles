#!/usr/bin/env python3
"""Check the generated document inventory, search index, and local links."""
from collections import Counter
from html.parser import HTMLParser
import json
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

from build import LANGS, OUT, ROOT, SECTIONS, SITE, SOURCE


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.search = None
        self.in_search = False
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "script" and attrs.get("id") == "search-index":
            self.in_search = True
        if tag == "a" and attrs.get("href"):
            self.links.add(attrs["href"])
        if tag == "img" and attrs.get("src"):
            self.links.add(attrs["src"])

    def handle_data(self, data):
        if self.in_search:
            self.search = json.loads(data)

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_search = False


def target_for(current, link):
    url = urlsplit(link)
    if url.netloc and url.netloc != urlsplit(SITE["url"]).netloc:
        return None, ""
    if url.scheme and url.scheme not in {"http", "https"}:
        return None, ""
    path = unquote(url.path)
    if url.netloc or path.startswith("/"):
        target = OUT / path.lstrip("/")
    else:
        target = current.parent / path if path else current
    target = target.resolve()
    if target.is_dir():
        target /= "index.html"
    return target, unquote(url.fragment)


def main():
    docs = {f"{section}/{doc}" for section, _, _, entries in SECTIONS for doc, _, _ in entries}
    sources = {p.relative_to(SOURCE).with_suffix("").as_posix() for p in SOURCE.rglob("*.md")}
    expected = {OUT / f"{doc}.html" for doc in docs}
    expected |= {OUT / section / "index.html" for section, *_ in SECTIONS}
    expected |= {OUT / "index.html", OUT / "changes.html"}
    pages = {p: Page(p) for p in OUT.rglob("*.html")}
    errors = [f"Unlisted or missing Markdown: {p}" for p in sorted(docs ^ sources)]
    errors += [f"Unexpected or missing HTML: {p.relative_to(ROOT)}" for p in sorted(expected ^ pages.keys())]
    search_expected = Counter((OUT / f"{doc}.html", lang) for doc in docs for lang in LANGS)

    for path, page in sorted(pages.items()):
        name = path.relative_to(OUT)
        for link in sorted(page.links):
            target, fragment = target_for(path, link)
            if target is None:
                continue
            if not target.is_relative_to(OUT) or not target.is_file():
                errors.append(f"{name}: missing local link {link}")
            elif fragment and target in pages and fragment not in pages[target].ids:
                errors.append(f"{name}: missing local anchor {link}")
        entries = Counter((target_for(path, item["u"])[0], item["l"]) for item in page.search or [])
        if entries != search_expected:
            errors.append(f"{name}: incomplete or inconsistent search index")

    sitemap = ElementTree.parse(OUT / "sitemap.xml")
    sitemap_paths = Counter(target_for(OUT / "index.html", loc.text or "")[0] for loc in sitemap.iterfind(".//{*}loc"))
    if sitemap_paths != Counter(list(expected)):
        errors.append("sitemap.xml does not match the generated page inventory")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(pages)} pages: source inventory, local links, sitemap, and {len(search_expected)} search entries per page")


if __name__ == "__main__":
    main()
