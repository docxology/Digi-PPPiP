"""The advertised API index check must be reproducible and read-only."""

from pathlib import Path
import subprocess
import sys

import pytest

from _api_docs import render_api_index

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/build_api_docs.py"


def test_tracked_index_matches_public_modules():
    assert (ROOT / "docs/api/index.md").read_bytes() == render_api_index(ROOT).encode()


def test_index_requires_source_files(tmp_path):
    with pytest.raises(ValueError, match="No public Python modules"):
        render_api_index(tmp_path)


def test_check_detects_missing_modified_and_stale_files_without_writing(tmp_path):
    def run(option):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(tmp_path), option],
            cwd=tmp_path, capture_output=True, text=True, timeout=10, check=False,
        )

    src = tmp_path / "src"
    src.mkdir()
    (src / "module.py").write_text("raise RuntimeError('do not import')\n")
    (src / "_helper.py").touch()
    index = tmp_path / "docs/api/index.md"
    assert run("--check").returncode == 1
    assert not index.exists()
    assert run("--write").returncode == 0
    assert run("--check").returncode == 0
    original = index.read_bytes()
    assert b"src/module.py" in original and b"_helper.py" not in original
    index.write_bytes(original + b"stale")
    assert run("--check").returncode == 1
    assert index.read_bytes() == original + b"stale"
    assert run("--write").returncode == 0
    assert index.read_bytes() == original
    (src / "added.py").touch()
    assert run("--check").returncode == 1
    assert index.read_bytes() == original
