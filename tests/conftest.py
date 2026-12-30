"""Build the real Hugo site once per test session."""

import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def site(tmp_path_factory):
    """Build production output once for all rendered-content checks."""
    destination = tmp_path_factory.mktemp("production-site")
    subprocess.run(
        ["hugo", "--destination", str(destination)],
        cwd=ROOT, check=True, capture_output=True, text=True,
    )
    return destination
