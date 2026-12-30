"""Exercise the production templates with an expanded registry in isolation."""

import json
import shutil
import subprocess
from pathlib import Path

from tix_tags import REGISTRY, validate_registry

ROOT = Path(__file__).resolve().parents[1]


def test_more_tags_with_34_actions(tmp_path):
    """Check that new codes need no layout edits and unused codes stay out of the menu.

    How:
    1. Copy the real Hugo templates and action adapter to a temporary site.
    2. Publish one synthetic entry per action and leave one action unused.
    3. Check the pinned names, search field and all additional filters.
    """
    for directory in ("assets", "layouts", "templates", "themes/PaperMod", "content/tags"):
        shutil.copytree(ROOT / directory, tmp_path / directory, ignore=shutil.ignore_patterns(".git"))
    shutil.copy(ROOT / "hugo.toml", tmp_path)
    (tmp_path / "data").mkdir()
    entries = tmp_path / "content/tix"
    entries.mkdir()
    registry = json.loads(REGISTRY.read_text())
    for suffix in "abcdefghijklmnopqrstuvwx":
        registry["actions"]["TIZ" + suffix] = "TodayISample" + suffix
    for code, name in validate_registry(registry).items():
        (entries / f"{code}.md").write_text(
            f'---\ntitle: "{code}"\ndate: 2025-01-01\ntags: ["TIX", "{code}", "{name}"]\n---\n\nExample.\n'
        )
    registry["actions"]["TIUnused"] = "TodayIUnused"
    (tmp_path / "data/tix.json").write_text(json.dumps(registry))
    subprocess.run(["hugo"], cwd=tmp_path, check=True)
    page = (tmp_path / "public/tix/index.html").read_text()
    assert page.count("data-term=") == len(registry["actions"]) - 4
    assert 'type="search" aria-label="Find a tag"' in page
    assert 'href="/tags/tizx/"' in page
    assert "TIUnused" not in page
    assert 'href="/tags/tit/"' in page
