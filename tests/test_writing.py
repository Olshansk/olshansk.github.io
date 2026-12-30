"""Compare action archives and feeds with the published article metadata."""

import hashlib
import json
import re
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest

from migrate_writing import migrate
from tix_tags import ACTIONS, REGISTRY, tags_for, validate_registry

ROOT = Path(__file__).resolve().parents[1]
SIGNUP = 'action="https://buttondown.com/api/emails/embed-subscribe/olshansky"'
BLOG = "2026-07-05-saving-human-intelligence"


def feed(site, route):
    """Return the unique article paths in a generated feed."""
    items = ET.parse(site / route / "index.xml").findall("./channel/item")
    paths = [urlsplit(item.findtext("link")).path for item in items]
    assert len(paths) == len(set(paths)), route
    return set(paths)


def test_reviewed_blog_migration(site):
    """Check the reviewed July blog against its pre-migration source fingerprint."""
    fixtures = ROOT / "tests/fixtures/tix"
    truth = json.loads((fixtures / "ground_truth.core.json").read_text())
    expected = json.loads((fixtures / "expect.output.json").read_text())
    assert truth["caseId"] == expected["caseId"]
    assert truth["schemaVersion"] == expected["schemaVersion"] == 1
    route = expected["path"]
    header = (ROOT / f"content/tix/{BLOG}.md").read_text().split("---", 2)[1]
    assert f'date: {truth["date"]}' in header
    assert f'draft: {json.dumps(truth["draft"])}' in header
    assert f'categories: {json.dumps(truth["categories"])}' in header
    assert f'tags: {json.dumps(expected["tags"])}' in header
    assert f'topics: {json.dumps(expected["topics"])}' in header
    assert truth["tags"][1:] == expected["topics"]
    article = site / route.strip("/")
    assert hashlib.sha256((article / "index.md").read_bytes()).hexdigest() == truth["bodySha256"]
    assert (article / "index.html").read_text().count(SIGNUP) == expected["signupForms"]
    for code in expected["visibleIn"] + expected["absentFrom"]:
        archive = "tix" if code == "TIX" else f"tags/{code.lower()}"
        listing = (site / archive / "index.html").read_text()
        count = expected["articleCount"] if code in expected["visibleIn"] else 0
        assert listing.count(f'href="https://olshansky.info{route}"') == count
    for path in expected["feedMembership"]:
        assert route in feed(site, path.removesuffix("index.xml").strip("/"))


def test_all_entries_including_drafts_have_registered_tags():
    for path in (ROOT / "content/tix").glob("*.md"):
        if path.name == "_index.md":
            continue
        text = path.read_text()
        header = text.split(text[:3], 2)[1]
        field = re.search(r"^tags *[:=] *(.*)$", header, re.M)
        assert field, path
        tags = json.loads(field[1])
        assert len(tags) == 3 and tags[1] in ACTIONS and tags == tags_for(tags[1]), path
        assert not re.search(r"^(?:aliases|url) *[:=]", header, re.M), path


def test_only_current_writing_routes(site):
    for section in ("posts", "thoughts", "reading"):
        assert not any(p.is_file() for p in (ROOT / "content" / section).rglob("*"))
        assert not (site / section).exists()
    assert not (site / "tags/blog").exists()
    home = (site / "index.html").read_text()
    assert home.count('class="button" href="/tix/"') == 1
    assert home.count('title="TIX (Blog)"') == 2
    assert "Get new posts by email" in home
    assert 'title="Writing"' not in home
    assert 'title="Blog"' not in home
    assert 'href="/tix/"' in (site / "404.html").read_text()


def test_actions_match_the_published_articles_in_both_tag_spellings(site):
    """Cross-check membership using the page metadata, independent of the listings.

    How:
    1. Index individual articles by both action names.
    2. Compare exact URL sets with all archive listings, feeds and search results.
    3. Check visible badges, selected filter and canonical URL for each view.
    """
    groups = defaultdict(set)
    for path in (site / "tix").glob("*/index.html"):
        article = path.read_text()
        tags = re.findall(r'property="article:tag" content="([^"]+)"', article)
        assert len(tags) == 3 and tags[1] in ACTIONS and tags == tags_for(tags[1]), path
        url = f"/tix/{path.parent.name}/"
        assert re.findall(r'<link rel="canonical" href="(.*?)"', article) == ["https://olshansky.info" + url]
        footer = re.search(r'<ul class="post-tags">(.*?)</ul>', article, re.S)[1]
        assert re.findall(r'>(#[^<]+)</a>', footer) == ["#" + tag for tag in tags]
        for tag in tags:
            groups[tag].add(url)
    entries = groups["TIX"]
    assert entries and entries <= feed(site, "")
    assert entries == feed(site, "tix")
    search = json.loads((site / "index.json").read_text())
    assert entries == {urlsplit(row["permalink"]).path for row in search if "/tix/" in row["permalink"]}
    for tag, urls in groups.items():
        code = next((k for k, name in ACTIONS.items() if name == tag), tag)
        route = f"tags/{tag.lower()}"
        assert feed(site, route) == urls, tag
        page = (site / route / "index.html").read_text()
        canonical = "tix" if code == "TIX" else "tags/" + ACTIONS[code].lower()
        assert f'rel="canonical" href="https://olshansky.info/{canonical}/"' in page
        assert page.count('aria-current="page"') == 1
        cards = re.findall(r'<article class="post-entry writing-entry">(.*?)</article>', page, re.S)
        assert len(cards) == len(urls)
        assert {urlsplit(re.search(r'class="entry-link".*?href="(.*?)"', card)[1]).path
                for card in cards} == urls
        for card in cards:
            badges = re.findall(r'>(#[^<]+)</a>', card)
            assert len(badges) == 2 and badges[1] == "#" + ACTIONS[badges[0][1:]]
            if code != "TIX":
                assert badges[0] == "#" + code
            assert 'class="meta-published"' in card


def test_archive_controls_and_metadata(site):
    listing = (site / "tix/index.html").read_text()
    assert "<h1>TIX (Blog)</h1>" in listing
    pins = re.search(r'<div class="tix-pins">(.*?)</div>', listing, re.S)[1]
    assert re.findall(r"<b>(.*?)</b>", pins) == ["TIX", "TIQ", "TIB", "TIT"]
    assert '<details class="tix-more">' in listing
    assert "Today I X. The X is" not in listing
    assert "malformed post" not in listing
    assert 'href="/tix/index.xml"' in listing
    assert len(re.findall(r'<a[^>]+href="[^"]+index.xml"', listing)) == 1
    assert 'class="year-title"' in listing
    assert not (site / "tix/this-is-crazy").exists()
    assert "A running log of ideas" in (site / "ideas/index.html").read_text()
    assert (site / "quotes/index.html").exists()
    for slug in (BLOG, "2026-08-15-leadership-start-vs-scale", "2026-12-26-working-with-enterprises"):
        page = (site / f"tix/{slug}/index.html").read_text()
        card = next(c for c in re.findall(r"<article.*?</article>", listing, re.S) if f"/{slug}/" in c)
        for view in (page, card):
            assert 'class="meta-reading-time"' in view and 'class="meta-word-count"' in view
            if slug.startswith("2026-12-26"):
                assert 'class="meta-started"' in view


def test_every_entry_links_to_its_neighbors_in_archive_order(site):
    listing = (site / "tix/index.html").read_text()
    urls = re.findall(r'class="entry-link"[^>]*href="([^"]+)"', listing)
    paths = [urlsplit(url).path for url in urls]
    assert set(paths) == feed(site, "tix")
    for i, path in enumerate(paths):
        page = (site / unquote(path.strip("/")) / "index.html").read_text()
        nav = re.findall(r'<nav class="writing-nav".*?</nav>', page, re.S)
        assert len(nav) == 1, path
        assert page.index("</article>") < page.index(nav[0]) < page.index("</main>"), path
        expected = []
        if i > 0:
            expected.append((paths[i - 1], "prev"))
        if i + 1 < len(paths):
            expected.append((paths[i + 1], "next"))
        assert re.findall(r'<a href="([^"]+)" rel="(prev|next)">', nav[0]) == expected, path


def test_signup_above_footer_and_archive_filters_only(site):
    for path in site.rglob("*.html"):
        page = path.read_text()
        if '<body' in page and '<main class="main">' in page:
            footer = page[page.index("</main>"):page.index('<footer class="footer">')]
            assert footer.count(SIGNUP) == 1, path
            filters = page.find('class="tix-filters"')
            if filters != -1:
                assert page[:filters].count(SIGNUP) == 1, path
            assert page.count(SIGNUP) == (2 if filters != -1 else 1), path
            assert "mailerlite" not in page.lower()
    for suffix in ("xml", "md", "txt", "json"):
        for path in site.rglob(f"*.{suffix}"):
            data = path.read_text()
            assert "buttondown.com/api/emails/embed-subscribe" not in data, path
            assert "olshansky.info/posts/" not in data, path
    toc = (site / "llms.txt").read_text()
    assert toc.count(f"https://olshansky.info/tix/{BLOG}/") == 1
    assert "/tix/this-is-crazy/" not in toc
    full = (site / "llms-full.txt").read_text()
    assert (site / f"tix/{BLOG}/index.md").read_text().strip() in full


@pytest.mark.parametrize("code,name", [
    ("TIX", "TodayICaptured"), ("TIL", "TodayIQUOTED"), ("TIB", "TodayIThought"),
])
def test_registry_rejects_collisions(code, name):
    registry = json.loads(REGISTRY.read_text())
    registry["actions"][code] = name
    with pytest.raises(ValueError):
        validate_registry(registry)


def test_migrate_selected_draft_only(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    draft = Path("content/posts/test.md")
    target = Path("content/tix/test.md")
    draft.parent.mkdir(parents=True)
    target.parent.mkdir()
    body = "\nExact prose.\n\n---\n\n![Alt](/images/posts/test.webp)\n"
    raw = ('---\ndraft: true\ndate: 2026-08-11\nstarted: 2026-03-21\n'
           'tags: ["blog", "AI", "Thought"]\naliases: ["/thoughts/test/"]\n---\n' + body)
    draft.write_text(raw)
    assert migrate(draft, False) == target.resolve()
    assert draft.read_text() == raw and not target.exists()
    target.write_text("Other draft")
    with pytest.raises(FileExistsError):
        migrate(draft, True)
    assert target.read_text() == "Other draft" and draft.read_text() == raw
    target.unlink()
    migrate(draft, True)
    assert not draft.exists()
    assert target.read_text() == (
        '---\ndraft: true\ndate: 2026-08-11\nstarted: 2026-03-21\n'
        'tags: ["TIX", "TIT", "TodayIThought"]\ntopics: ["AI"]\n---\n' + body
    )
    with pytest.raises(ValueError):
        migrate(target, True)


def test_upgrade_two_tag_draft_without_changing_its_author(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    path = Path("content/tix/reading.md")
    path.parent.mkdir(parents=True)
    raw = '+++\ntags = ["TIX", "TodayIRead"]\nauthor = ["A", "B"]\n+++\n\n> A quote.\n'
    path.write_text(raw)
    migrate(path, True)
    assert path.read_text() == raw.replace('"TodayIRead"', '"TIR", "TodayIRead"')
