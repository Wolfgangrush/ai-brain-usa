"""Tests for the Vaquill Open US Law licence correction and commercial opt-in gate."""

from __future__ import annotations

import importlib.util
import sqlite3
from pathlib import Path
from unittest.mock import MagicMock

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

_spec = importlib.util.spec_from_file_location(
    "fetch_open_us_law", REPO_ROOT / "scripts" / "fetch_open_us_law.py"
)
fetcher = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fetcher)

THREE_FILES = [
    REPO_ROOT / "scripts" / "fetch_open_us_law.py",
    REPO_ROOT / "aibrain_usa" / "tier2_statutes.py",
    REPO_ROOT / "KNOWLEDGE_PROVENANCE.md",
]

SAMPLE_FIXTURE = {
    "statutes": [
        {
            "act_id": "STATE_AK_T11_C11.76_S11.76.115",
            "citation": "Alaska Stat. § 11.76.115",
            "text": "Sample statutory text.",
        }
    ],
    "constitutions": [],
}


@pytest.mark.parametrize("path", THREE_FILES, ids=lambda p: p.name)
def test_no_unqualified_cc_by_4_0_token(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    assert "CC-BY-4.0" not in text
    assert "cc-by-4.0" not in text.lower()


def test_manifest_carries_cc_by_nc_4_0(tmp_path: Path) -> None:
    db_path = tmp_path / "manifest_check.sqlite3"
    fetcher.build_db(
        db_path,
        SAMPLE_FIXTURE,
        mode="test",
        fetched_at="2026-12-22T00:00:00Z",
    )
    conn = sqlite3.connect(db_path)
    try:
        manifest = dict(conn.execute("SELECT key, value FROM manifest").fetchall())
    finally:
        conn.close()

    assert manifest["license"] == "CC-BY-NC-4.0"
    assert "CC BY-NC 4.0 (non-commercial)" in manifest["attribution"]


def test_commercial_gate_blocks_when_required_and_env_unset(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(fetcher, "REQUIRE_COMMERCIAL_LICENCE", True, raising=False)
    monkeypatch.delenv("VAQUILL_COMMERCIAL_LICENCE", raising=False)
    sample_mock = MagicMock(return_value=SAMPLE_FIXTURE)
    full_mock = MagicMock()
    monkeypatch.setattr(fetcher, "fetch_sample", sample_mock)
    monkeypatch.setattr(fetcher, "fetch_full", full_mock)

    dest = tmp_path / "blocked.sqlite3"
    rc = fetcher.main(["--dest", str(dest)])

    assert rc == 3
    sample_mock.assert_not_called()
    full_mock.assert_not_called()
    assert not dest.exists()
    err = capsys.readouterr().err
    assert "VAQUILL_COMMERCIAL_LICENCE=yes" in err


def test_commercial_gate_allows_when_required_and_env_yes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert hasattr(fetcher, "REQUIRE_COMMERCIAL_LICENCE")
    monkeypatch.setattr(fetcher, "REQUIRE_COMMERCIAL_LICENCE", True)
    monkeypatch.setenv("VAQUILL_COMMERCIAL_LICENCE", "yes")
    sample_mock = MagicMock(return_value=SAMPLE_FIXTURE)
    monkeypatch.setattr(fetcher, "fetch_sample", sample_mock)

    dest = tmp_path / "allowed.sqlite3"
    rc = fetcher.main(["--dest", str(dest)])

    assert rc == 0
    sample_mock.assert_called_once()
    assert dest.exists()


def test_commercial_gate_allows_by_default_without_env(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert fetcher.REQUIRE_COMMERCIAL_LICENCE is False
    monkeypatch.delenv("VAQUILL_COMMERCIAL_LICENCE", raising=False)
    sample_mock = MagicMock(return_value=SAMPLE_FIXTURE)
    monkeypatch.setattr(fetcher, "fetch_sample", sample_mock)

    dest = tmp_path / "default.sqlite3"
    rc = fetcher.main(["--dest", str(dest)])

    assert rc == 0
    sample_mock.assert_called_once()
    assert dest.exists()
