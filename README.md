# Digi-PPPiP — Digital Partner Pen Play in Parallel

Digi-PPPiP studies how two partners interact through a shared drawing surface. The repository contains the research manuscript, deterministic computational illustrations, and a React and Socket.IO demonstration. The illustrations and dashboard values are simulated.

- [Documentation](docs/INDEX.md) covers the software, study boundaries, and local checks.
- [Manuscript](docs/manuscript/README.md) and [Template rendering](docs/RENDERING.md) describe the maintained source and reproduction procedure.
- [Published paper PDF](Digi-PPPiP_combined.pdf), [version DOI](https://doi.org/10.5281/zenodo.21815705), and [concept DOI](https://doi.org/10.5281/zenodo.21815704) identify the retained publication.
- [Local drawing demo with Node.js setup](docs/web-app.md), [license](LICENSE), and [citation](CITATION.cff).

## Tests

Run the local tests and gates from the repository root with `uv sync --locked` and `uv run pytest -q`; see [docs/TESTING.md](docs/TESTING.md) and [docs/verification.md](docs/verification.md).
