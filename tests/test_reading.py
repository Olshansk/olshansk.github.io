"""Check the rendered reading section, attribution, and feed boundaries."""

import html
import json
import re
import xml.etree.ElementTree as ET

SLUG = "2026-10-17-human-attention-is-the-bottleneck"
SOURCE = "https://www.anthropic.com/research/employment-at-anthropic"
AUTHORS = ["Nathan Wilmers", "Regina Catipon", "Maxim Massenkoff", "Peter McCrory"]
QUOTE = (
    "This acceleration makes human attention the bottleneck for agent output. "
    "Even among non-technical employees, reading all the output of their Claude agents "
    "would take half their work week. In response, employees turn to “meta-work,” "
    "of building visibility tools and monitoring agent pipelines."
)


def test_quote_and_source_render_with_original_author_metadata(site):
    page = (site / "tix" / SLUG / "index.html").read_text()
    blockquote = re.search(r"<blockquote[^>]*>(.*?)</blockquote>", page, re.S).group(1)
    assert html.unescape(re.sub(r"<[^>]+>", "", blockquote)).strip() == QUOTE
    assert f'href="{SOURCE}"' in page
    assert 'name="author" content="Daniel Olshansky"' not in page
    assert 'property="article:author" content="Daniel Olshansky"' not in page
    assert ', '.join(AUTHORS) in page
    schemas = [json.loads(item) for item in re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', page, re.S
    )]
    articles = [item for item in schemas if item.get("@type") in {"Article", "BlogPosting"}]
    assert articles
    for article in articles:
        assert [author["name"] for author in article["author"]] == AUTHORS


def test_reading_feed_contains_complete_quote_and_attribution(site):
    items = ET.parse(site / "tix/index.xml").findall("./channel/item")
    assert items
    assert all("/tix/" in item.findtext("link") for item in items)
    item = next(item for item in items if SLUG in item.findtext("link"))
    content = item.findtext("{http://purl.org/rss/1.0/modules/content/}encoded")
    assert QUOTE in html.unescape(re.sub(r"<[^>]+>", "", content))
    assert SOURCE in content
    assert all(author in content for author in AUTHORS)
