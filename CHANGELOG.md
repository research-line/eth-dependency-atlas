# Changelog

## Unreleased

- Repository hygiene: added CI workflow (`.github/workflows/ci.yml`), Dependabot config for GitHub Actions, tooling-only `pyproject.toml`, `.gitignore` cache entries, and read-only contract tests (`tests/test_repo_contract.py`).
- Documented `coll_final.py` in `scripts/README.md`.
- Released dataset files (`data/`), reports (`reports/`), methods (`methods/`), scripts (`scripts/*.py`), and `CITATION.cff` remain unchanged.

## v0.3.0 — 2026-11-07 (first public release)

- Repository made public; first Zenodo release of the dataset as of v0.3 (no data changes): concept DOI [10.5281/zenodo.24024060](https://doi.org/10.5281/zenodo.24024060), version DOI 10.5281/zenodo.24024062.
- Banner added (`assets/banner.png`), README notes OpenAlex (CC0) as metadata source.

## v0.3 — 2026-11-06 (private)

- Full-text check (open-access versions): 11 works fulltext-confirmed (COL-0007, COL-0008 to COL-0015, COL-0019, COL-0020); the statement is located and the size measure fits the linear encoding. An independent review is still pending.
- COL-0021 (exponential-time approximation, Gap-ETH) **rejected after full text**: the bounds exp(n^{1-o(1)}/r^{1+o(1)}) are not contradicted by a 2^{n/(log n)^{1/2-o(1)}} algorithm. Entry kept for transparency.
- Still candidates (no open full text found yet): COL-0005, COL-0006, COL-0016, COL-0017, COL-0018.

## v0.2 — 2026-11-06 (private)

- Collision-candidate run (73 prefiltered works, brief v2, Claude Sonnet + Gemini 4 Argon, adjudicated): collision list extended by COL-0008 to COL-0021 (13 candidates, 1 conditional).
- Raw outputs in `data/raw/collision_run_2026-11-06/`, report `reports/collision_run_2026-11-06.md`.

## v0.1 — 2026-11-06 (private)

- Pilot of 50 works (Claude Sonnet + Gemini 4 Argon, κ = 0.75), raw atlas and classifications.
- Collision list v0.1: 4 source-stated (COL-0001 to COL-0004) and 3 candidate entries (COL-0005 to COL-0007).
- Rescue map v0.1: 7 entries.
- Methods, briefs v1/v2, scripts.
