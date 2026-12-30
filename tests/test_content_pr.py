"""Validate capture text preservation and isolated PR submission boundaries."""

import os
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

import content_pr
from tix_tags import ACTIONS


def test_make_new_tix_forwards_raw_text_and_action(tmp_path):
    """Stub uv so the Make interface cannot submit a draft PR."""
    stub = tmp_path / "uv"
    stub.write_text('#!/bin/sh\nprintf "%s\\n" "$@" "$ACTION" "$TITLE" "$TEXT" > capture-args\n')
    stub.chmod(0o755)
    subprocess.run(
        ["make", "-f", str(content_pr.ROOT / "Makefile"), "new_tix", "ACTION=TIT",
         "TITLE=Costs $20", "TEXT=I spent $200."],
        cwd=tmp_path, env={**os.environ, "PATH": f"{tmp_path}:{os.environ['PATH']}"},
        check=True, capture_output=True, text=True,
    )
    assert (tmp_path / "capture-args").read_text().splitlines() == [
        "run", "python", "scripts/content_pr.py", "tix", "TIT", "Costs $20", "I spent $200.",
    ]


def test_excerpt_preserves_multiline_text_and_source():
    path, rendered = content_pr.build_entry("excerpt", {
        "TITLE": 'A "quoted" title', "TEXT": '“Exact words.”\n\nSecond paragraph.',
        "SOURCE": "https://example.com/source", "AUTHOR": "Original Author", "DATE": "2026-10-17",
    })
    assert str(path) == "content/tix/2026-10-17-a-quoted-title.md"
    assert '> “Exact words.”\n>\n> Second paragraph.' in rendered
    assert 'author: ["Original Author"]' in rendered
    assert 'tags: ["TIX", "TIR", "TodayIRead"]' in rendered
    assert '— Original Author, <https://example.com/source>' in rendered


def test_blog_file_is_publishable(tmp_path):
    source = tmp_path / "body.md"
    source.write_text("# My heading\n\nOriginal prose.")
    path, rendered = content_pr.build_entry("blog", {"TITLE": "My post", "BODY_FILE": str(source)})
    assert path.parent == Path("content/tix")
    assert 'tags: ["TIX", "TIB", "TodayIBlogged"]' in rendered
    assert 'author: "Daniel Olshansky"' in rendered
    assert 'draft: false' in rendered
    assert source.read_text() in rendered


@pytest.mark.parametrize("code,action", ACTIONS.items())
def test_new_tix_uses_registry_and_preserves_attribution(code, action):
    values = {
        "ACTION": code, "TITLE": "A capture", "TEXT": "Exact words", "DATE": "2026-10-17",
        "SOURCE": "https://example.com/source", "AUTHOR": "Source Author",
    }
    path, rendered = content_pr.build_entry("tix", values)
    assert path == Path("content/tix/2026-10-17-a-capture.md")
    assert f'tags: ["TIX", "{code}", "{action}"]' in rendered
    if code in {"TIQ", "TIR"}:
        assert 'author: ["Source Author"]' in rendered
        assert "> Exact words\n\n— Source Author, <https://example.com/source>" in rendered
    else:
        assert 'author: "Daniel Olshansky"' in rendered
        assert rendered.endswith("\n\nExact words\n")


@pytest.mark.parametrize("code", ["", "TIX", "TIZ", "TodayIBlogged"])
def test_new_tix_rejects_unregistered_actions(code):
    with pytest.raises(ValueError, match="ACTION"):
        content_pr.build_entry("tix", {"ACTION": code, "TITLE": "Test", "TEXT": "Body"})


def test_local_reading_template_uses_registered_tags():
    template = (content_pr.ROOT / "templates/reading.md").read_text()
    assert f'tags: ["TIX", "TIR", "{ACTIONS["TIR"]}"]' in template


def test_new_entries_appear_in_normal_production_build(tmp_path):
    content = tmp_path / "content"
    destination = tmp_path / "public"
    paths = {}
    for kind, code in (("blog", "TIB"), ("quote", "TIQ"), ("excerpt", "TIR"), ("tix", "TIT")):
        path, rendered = content_pr.build_entry(kind, {
            "TITLE": f"Publishable {kind}", "TEXT": "Complete original text.", "ACTION": code,
            "DATE": "2026-01-01", "SOURCE": "https://example.com/source", "AUTHOR": "Source Author",
        })
        entry = content / path.relative_to("content")
        entry.parent.mkdir(parents=True, exist_ok=True)
        entry.write_text(rendered)
        paths[code] = path
    subprocess.run([
        "hugo", "--environment", "production", "--buildDrafts=false", "--buildFuture=false",
        "--contentDir", str(content), "--destination", str(destination),
    ], cwd=content_pr.ROOT, check=True, capture_output=True, text=True)
    for code, path in paths.items():
        page = (destination / "tix" / path.stem / "index.html").read_text()
        assert path.stem in (destination / "tix/index.xml").read_text()
        action = ACTIONS[code]
        assert f'>#{code}<' in page
        assert f'>#{action}<' in page
        assert 'id="adjacent-posts"' in page
        items = ET.parse(destination / f"tags/{action.lower()}/index.xml").findall("./channel/item")
        assert len(items) == 1
        assert items[0].findtext("link").endswith(f"/tix/{path.stem}/")


@pytest.mark.parametrize("kind", ["excerpt", "tix"])
@pytest.mark.parametrize("values", [
    {"TITLE": "Missing body"},
    {"TITLE": "Missing credit", "TEXT": "Words"},
    {"TITLE": "Missing author", "TEXT": "Words", "SOURCE": "https://example.com/"},
    {"TITLE": "Missing source", "TEXT": "Words", "AUTHOR": "A"},
    {"TITLE": "Bad source", "TEXT": "Words", "AUTHOR": "A", "SOURCE": "javascript:alert(1)"},
])
def test_invalid_excerpt_fails_before_git_operations(kind, values):
    with pytest.raises(ValueError):
        content_pr.build_entry(kind, {**values, "ACTION": "TIR"})


def test_pr_isolated_and_only_entry_staged(monkeypatch, tmp_path):
    commands = []
    monkeypatch.setattr(content_pr.tempfile, "mkdtemp", lambda **kwargs: str(tmp_path))
    monkeypatch.setattr(content_pr.sys, "argv", ["content_pr.py", "quote"])
    for key, value in {"TITLE": "A quote", "TEXT": "Exact words", "DATE": "2026-10-17"}.items():
        monkeypatch.setenv(key, value)
    for key in ("BODY_FILE", "AUTHOR", "SOURCE"):
        monkeypatch.delenv(key, raising=False)

    def fake_run(*args, cwd=content_pr.ROOT):
        commands.append((args, cwd))
        if args[:3] == ("git", "worktree", "add"):
            (tmp_path / "worktree").mkdir()
        if args[:3] == ("git", "worktree", "remove"):
            import shutil
            shutil.rmtree(tmp_path / "worktree")
        return "https://github.com/example/blog/pull/1" if args[:3] == ("gh", "pr", "create") else ""

    monkeypatch.setattr(content_pr, "run", fake_run)
    assert content_pr.main() == 0
    staged = [args for args, cwd in commands if args[:2] == ("git", "add")]
    assert staged == [("git", "add", "--", "content/tix/2026-10-17-a-quote.md")]
    assert any(args[:3] == ("gh", "pr", "create") and "--draft" in args for args, _ in commands)
    assert all(cwd != content_pr.ROOT for args, cwd in commands if args[:2] == ("git", "commit"))
    assert not any("merge" in args for args, _ in commands)
