"""Version and attribution metadata must agree across all release surfaces."""

from __future__ import annotations

from datetime import date
import json
import re
import tomllib
from pathlib import Path

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _config() -> dict:
    return yaml.safe_load((PROJECT_ROOT / "docs" / "manuscript" / "config.yaml").read_text(encoding="utf-8"))


def _citation() -> dict:
    return yaml.safe_load((PROJECT_ROOT / "CITATION.cff").read_text(encoding="utf-8"))


def _pyproject() -> dict:
    return tomllib.loads((PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8"))


def test_versions_are_aligned():
    pyproject_version = _pyproject()["project"]["version"]
    metadata = json.loads((PROJECT_ROOT / "codemeta.json").read_text())
    citation_version = _citation()["version"]
    changelog = (PROJECT_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    released = re.findall(r"^## \[([^\]]+)\]", changelog, re.MULTILINE)
    assert released[1] == pyproject_version
    assert released[0] == "Unreleased"
    guide = PROJECT_ROOT / "docs/guides/versioning-and-releases.md"
    assert f"`{pyproject_version}`" in guide.read_text()
    assert pyproject_version == citation_version == metadata["version"]
    init = (PROJECT_ROOT / "src/__init__.py").read_text()
    assert f'__version__ = "{pyproject_version}"' in init.splitlines()
    day = date.fromisoformat(pyproject_version.replace(".", "-"))
    assert day.strftime("%Y.%m.%d") == pyproject_version
    assert f"## [{pyproject_version}] (planned)" in changelog.splitlines()
    config = _config()
    assert config["paper"]["version"] == config["publication"]["intended_version"] == pyproject_version
    assert config["publication"]["release_status"] == "unreleased"
    assert pyproject_version in config["paper"]["subtitle"]
    assert not {"doi", "version_doi", "version_record", "date_released"} & config["publication"].keys()


def test_paper_keeps_its_deposited_version_and_doi():
    paper = _config()
    citation = _citation()
    preferred = citation["preferred-citation"]
    assert "doi" not in citation and "date-released" not in citation
    publication = paper["publication"]
    assert publication["last_published_version"] == preferred["version"] == "1.0.0"
    assert preferred["title"] == paper["paper"]["title"]
    assert preferred["date-released"] == publication["last_published_date"] == "2026-08-06"
    assert preferred["doi"] == publication["last_published_doi"] == "10.5281/zenodo.21815705"
    assert publication["last_published_concept_doi"] == "10.5281/zenodo.21815704"
    assert publication["last_published_record"] == "https://zenodo.org/records/21815705"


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
    assert _citation()["preferred-citation"]["authors"] == citation_authors
    metadata = json.loads((PROJECT_ROOT / "codemeta.json").read_text())
    assert [f"{a['givenName']} {a['familyName']}" for a in metadata["author"]] == expected_names
    assert "orcid.org/0000-0002-9688-4730" in str(citation_authors[0]["orcid"])
    assert "orcid.org/0000-0001-6232-9096" in str(citation_authors[3]["orcid"])
