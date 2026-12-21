"""Check that pinned uv and ruff versions match the ones locked in uv.lock."""

import re
import tomllib
from pathlib import Path
from typing import Final

import pytest

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

SETUP_UV_PIN: Final[str] = (
    r"uses: astral-sh/setup-uv@.*\n(?:(?!\s*- ).*\n)*?\s+version: (\S+)"
)
UV_PRE_COMMIT_PIN: Final[str] = (
    r"repo: \S+/uv-pre-commit\n(?:(?!\s*- ).*\n)*?\s+rev: (\S+)"
)
RUFF_PRE_COMMIT_PIN: Final[str] = (
    r"repo: \S+/ruff-pre-commit\n(?:(?!\s*- ).*\n)*?\s+rev: v?(\S+)"
)


def locked_version(package: str) -> str:
    lock = tomllib.loads((REPO_ROOT / "uv.lock").read_text(encoding="utf-8"))
    return next(pkg["version"] for pkg in lock["package"] if pkg["name"] == package)


@pytest.mark.parametrize(
    ("package", "file", "pattern"),
    [
        ("uv", ".github/workflows/pr-workflow.yaml", SETUP_UV_PIN),
        ("uv", ".github/workflows/main-workflow.yaml", SETUP_UV_PIN),
        ("uv", ".pre-commit-config.yaml", UV_PRE_COMMIT_PIN),
        ("ruff", ".pre-commit-config.yaml", RUFF_PRE_COMMIT_PIN),
    ],
)
def test_pin_matches_lockfile(package: str, file: str, pattern: str):
    # Arrange
    expected: str = locked_version(package)
    content: str = (REPO_ROOT / file).read_text(encoding="utf-8")

    # Act
    pins: list[str] = [pin.strip("\"'") for pin in re.findall(pattern, content)]

    # Assert
    assert pins, f"No {package} version pin found in {file}"
    assert all(pin == expected for pin in pins), (
        f"uv.lock has {package} {expected}, but {file} pins {', '.join(pins)}"
    )
