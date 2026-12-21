"""Check that every pinned uv version matches the one locked in uv.lock."""

import re
import tomllib
from pathlib import Path
from typing import Final

import pytest

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

SETUP_UV_PIN: Final[str] = (
    r"uses: astral-sh/setup-uv@.*\n(?:(?!\s*- ).*\n)*?\s+version: (\S+)"
)
PRE_COMMIT_PIN: Final[str] = (
    r"repo: \S+/uv-pre-commit\n(?:(?!\s*- ).*\n)*?\s+rev: (\S+)"
)


def locked_uv_version() -> str:
    lock = tomllib.loads((REPO_ROOT / "uv.lock").read_text(encoding="utf-8"))
    return next(pkg["version"] for pkg in lock["package"] if pkg["name"] == "uv")


@pytest.mark.parametrize(
    ("file", "pattern"),
    [
        (".github/workflows/pr-workflow.yaml", SETUP_UV_PIN),
        (".github/workflows/main-workflow.yaml", SETUP_UV_PIN),
        (".pre-commit-config.yaml", PRE_COMMIT_PIN),
    ],
)
def test_uv_pin_matches_lockfile(file: str, pattern: str):
    # Arrange
    expected: str = locked_uv_version()
    content: str = (REPO_ROOT / file).read_text(encoding="utf-8")

    # Act
    pins: list[str] = [pin.strip("\"'") for pin in re.findall(pattern, content)]

    # Assert
    assert pins, f"No uv version pin found in {file}"
    assert all(pin == expected for pin in pins), (
        f"uv.lock has uv {expected}, but {file} pins {', '.join(pins)}"
    )
