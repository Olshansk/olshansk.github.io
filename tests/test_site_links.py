"""Verify internal targets on Hugo and on Vercel's slashless routes."""

import re
import unicodedata
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.anchors = set()
        self.links = set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        self.anchors.update(values.get(key) for key in ("id", "name"))
        for attr in ("href", "src", "poster"):
            if url := values.get(attr):
                self.links.add(url)


def normalize(path):
    return unicodedata.normalize("NFC", path)


def test_internal_links_and_anchors(site):
    """Check the built site without live HTTP requests.

    How:
    1. Index deployed files, links and anchor names.
    2. Resolve relative targets under both directory URL conventions.
    3. Validate decoded local destinations and fragments against the index.
    """
    files = {normalize("/" + path.relative_to(site).as_posix()): path
             for path in site.rglob("*") if path.is_file()}
    pages = {}
    for path, file in files.items():
        if path.endswith(".html"):
            page = PageLinks()
            page.feed(file.read_text())
            pages[path] = page
    for name in ("for-ai.json", "llms.txt"):
        pages["/" + name] = PageLinks()
        pages["/" + name].links.update(re.findall(
            r'https://olshansky[.]info/[^ )"\n]+', (site / name).read_text()
        ))
    for path, page in pages.items():
        source = path.removesuffix("index.html")
        for href in page.links:
            bases = {source} if href.startswith(("/", "https:", "http:", "#")) else {source, source.rstrip("/")}
            for base in bases:
                url = urlsplit(urljoin("https://olshansky.info" + base, href))
                if url.hostname not in {"olshansky.info", "www.olshansky.info"}:
                    continue
                target = normalize(unquote(url.path))
                if target == "/_vercel/insights/script.js":
                    continue  # Served by Vercel at the edge.
                if target not in files:
                    target = target.rstrip("/") + "/index.html"
                assert target in files, (base, href, target)
                if target in pages and url.fragment and not url.fragment.startswith(":~:"):
                    assert unquote(url.fragment) in pages[target].anchors, (base, href, target)
