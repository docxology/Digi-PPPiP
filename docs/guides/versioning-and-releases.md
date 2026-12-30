# Versioning and releases

Software and manuscript development use CalVer (`YYYY.MM.DD`). The current development
version is `2026.12.30`. Keep [pyproject.toml](../../pyproject.toml),
[the package version](../../src/__init__.py), the software version in
[CITATION.cff](../../CITATION.cff), [CodeMeta](../../codemeta.json), the draft version in the
[manuscript configuration](../manuscript/config.yaml) and
the latest planned [changelog entry](../../CHANGELOG.md) in sync. Update
`uv.lock` with `uv lock` and run the [verification checks](../verification.md).

The [published manuscript](../../Digi-PPPiP_combined.pdf) retains version
`1.0.0` from August 6, 2026. The preferred citation links to
[that edition on Zenodo](https://doi.org/10.5281/zenodo.21815705).
The [December 26, 2026 note](../releases/v1.0.0.md) records the repository
standards update. The paper’s date and DOI stay with the deposited edition.
The draft has its own version and no release date or DOI.

Before a release, regenerate derived documentation, run the checks, and add
release notes under `docs/releases/`. Tag only with maintainer authorization.
Preserve existing tags, DOIs and deposited outputs.
