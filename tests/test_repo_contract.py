"""Read-only contract tests for repository integrity, metadata, and CI hygiene."""

from __future__ import annotations

import ast
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = (
    "README.md",
    "CHANGELOG.md",
    "CITATION.cff",
    "CONTRIBUTING.md",
    "LICENSE",
    "LICENSE-DATA",
    "assets/banner.png",
    ".github/ISSUE_TEMPLATE/correction.yml",
    ".github/workflows/ci.yml",
    ".github/dependabot.yml",
    "methods/METHOD.md",
    "scripts/README.md",
)


def test_required_files_exist() -> None:
    missing = [rel for rel in REQUIRED_FILES if not (ROOT / rel).is_file()]
    assert not missing, f"Missing required files: {missing}"


def test_scripts_parse_and_are_documented() -> None:
    scripts_dir = ROOT / "scripts"
    script_readme = (scripts_dir / "README.md").read_text(encoding="utf-8")
    scripts = sorted(scripts_dir.glob("*.py"))
    assert scripts, "Expected at least one script in scripts/"
    undocumented = []
    for script in scripts:
        ast.parse(script.read_text(encoding="utf-8"), filename=str(script))
        if script.name not in script_readme:
            undocumented.append(script.name)
    assert not undocumented, f"Scripts missing from scripts/README.md: {undocumented}"


def test_csv_files_are_well_formed() -> None:
    csv_files = sorted((ROOT / "data").rglob("*.csv"))
    assert csv_files, "Expected CSV files in data/"
    for path in csv_files:
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        assert lines, f"CSV file is empty: {path.relative_to(ROOT)}"
        rows = list(csv.reader(lines, delimiter=";"))
        header = rows[0]
        assert len(header) >= 2, f"Expected semicolon-delimited header in {path.relative_to(ROOT)}"
        bad_rows = [idx for idx, row in enumerate(rows[1:], start=2) if len(row) != len(header)]
        assert not bad_rows, f"Inconsistent column counts in {path.relative_to(ROOT)} at rows {bad_rows}"


def test_json_files_are_valid_utf8() -> None:
    json_files = sorted((ROOT / "data").rglob("*.json"))
    assert json_files, "Expected JSON files in data/"
    for path in json_files:
        parsed = json.loads(path.read_text(encoding="utf-8"))
        assert isinstance(parsed, (dict, list)), f"Unexpected JSON root type in {path.relative_to(ROOT)}"


def test_readme_backtick_paths_exist() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    missing = []
    for match in re.finditer(r"`([^`]+)`", readme):
        token = match.group(1)
        if " " in token or token.startswith(("http", "10.", "2^", "O(")):
            continue
        if "/" in token or token.endswith((".md", ".csv", ".yml", ".cff", ".png", ".py")):
            if not (ROOT / token).exists():
                missing.append(token)
    assert not missing, f"Broken path references in README.md: {missing}"


def test_citation_cff_has_required_fields() -> None:
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    for field in ("cff-version:", "title:", "version:", "license:", "doi:", "repository-code:"):
        assert field in citation, f"Missing '{field}' in CITATION.cff"
    assert "10.5281/zenodo.24024060" in citation


def test_ci_workflow_hygiene_and_version_flexible_actions() -> None:
    workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert "permissions:\n  contents: read" in workflow
    assert re.search(r"actions/checkout@v\d+", workflow) or re.search(
        r"actions/checkout@[0-9a-f]{40}\s+#\s*v\d+", workflow
    ), "Expected version-flexible checkout action reference"
    assert re.search(r"actions/setup-python@v\d+", workflow) or re.search(
        r"actions/setup-python@[0-9a-f]{40}\s+#\s*v\d+", workflow
    ), "Expected version-flexible setup-python action reference"
    assert "pytest" in workflow


def test_pytest_basetemp_and_gitignore_hygiene() -> None:
    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert ".pytest_temp/" in gitignore
    assert ".pytest_temp" in pyproject
    assert "--basetemp" not in pyproject, "Do not set relative --basetemp in pyproject.toml addopts"
