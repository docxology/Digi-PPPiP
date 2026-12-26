"""Version and attribution metadata must agree across all release surfaces."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import yaml  # type: ignore[import-untyped]


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _config() -> dict:
    return yaml.safe_load((PROJECT_ROOT / "docs" / "manuscript" / "config.yaml").read_text(encoding="utf-8"))


def _citation() -> dict:
    return yaml.safe_load((PROJECT_ROOT / "CITATION.cff").read_text(encoding="utf-8"))


def _pyproject() -> dict:
    return tomllib.loads((PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8"))


def test_versions_are_aligned():
    pyproject_version = _pyproject()["project"]["version"]
    config_version = _config()["paper"]["version"]
    citation_version = _citation()["version"]
    changelog = (PROJECT_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    released = re.findall(r"^## \[([^\]]+)\]", changelog, re.MULTILINE)
    assert released[1] == pyproject_version
    assert pyproject_version == config_version == citation_version == "1.0.0"
    assert "## [Unreleased]" in changelog


def test_author_attribution_matches_manuscript():
    config_authors = _config()["authors"]
    expected_names = [author["name"] for author in config_authors]
    expected_emails = {author["name"]: author.get("email") for author in config_authors}

    pyproject_authors = _pyproject()["project"]["authors"]
    assert [author["name"] for author in pyproject_authors] == expected_names
    assert [author["email"] for author in pyproject_authors] == [
        expected_emails[name] for name in expected_names
    ]

    citation_authors = _citation()["authors"]
    citation_names = [
        f"{author['given-names']} {author['family-names']}" for author in citation_authors
    ]
    assert citation_names == expected_names
    assert "orcid.org/0000-0002-9688-4730" in str(citation_authors[0]["orcid"])
    assert "orcid.org/0000-0001-6232-9096" in str(citation_authors[3]["orcid"])
