# Changelog

All notable changes to Digi-PPPiP are documented in this file. The format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and uses
calendar versions (`YYYY.MM.DD`) for development after the 1.0.0 deposit.

## [Unreleased]

## [2026.12.30] (planned)

This development entry records repository changes. The [published paper](https://doi.org/10.5281/zenodo.21815705)
keeps its August 2026 version and DOI.

### Fixed

- Restore the API index check and document how to regenerate the module list.
- Correct the scholarship link and rebase local figure and bibliography links
  during manuscript hydration. The deposited edition remains unchanged.

### Added

- Tests for the development version, publication metadata and author order.

### Changed

- Use a calendar version for software and the draft, keep the paper as the
  preferred citation, and preserve all four authors in the metadata.
- Record the repository's MIT license in CodeMeta.
- Install PyYAML type stubs for the manuscript checker.

## [1.0.0] - 2026-08-06

### Added

- Published manuscript (Zenodo record 21815705, version 1.0) with deterministic
  computational figures, claim ledger, and reproducible hydration pipeline.
- Typed computational core for variational free energy, inter-brain synchrony,
  narrative information theory, and accessibility analysis.
- React/Vite + Socket.IO local drawing demo under `web-app/` with relay tests.
- Manuscript rendering through the docxology/template pipeline with generated
  figure registry and provenance checks.
