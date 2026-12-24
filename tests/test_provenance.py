from pathlib import Path

from provenance import build_provenance_manifest


def _write_manuscript(root: Path, *, section: str) -> None:
    manuscript_dir = root / "docs" / "manuscript"
    manuscript_dir.mkdir(parents=True)
    (manuscript_dir / "00_intro.md").write_text(section)
    (manuscript_dir / "config.yaml").write_text("paper: {}\n")
    (manuscript_dir / "references.bib").write_text("@misc{x, title={X}}\n")


def test_manuscript_hash_is_portable_across_checkout_roots(tmp_path):
    root_a = tmp_path / "checkout-a"
    root_b = tmp_path / "nested" / "checkout-b"
    for root in (root_a, root_b):
        _write_manuscript(root, section="# Intro\n")

    manifest_a = build_provenance_manifest(root_a)
    manifest_b = build_provenance_manifest(root_b)

    assert manifest_a.manuscript_hash
    assert manifest_a.manuscript_hash == manifest_b.manuscript_hash


def test_manuscript_hash_changes_when_content_changes(tmp_path):
    root = tmp_path / "checkout"
    _write_manuscript(root, section="# Intro\n")
    before = build_provenance_manifest(root).manuscript_hash

    (root / "docs" / "manuscript" / "00_intro.md").write_text("# Intro changed\n")

    assert build_provenance_manifest(root).manuscript_hash != before
