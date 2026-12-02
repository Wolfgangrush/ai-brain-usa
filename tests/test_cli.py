"""Tests for CLI subcommands and entry points."""

import sys
from pathlib import Path
from types import SimpleNamespace

from aibrain_usa import cli
from aibrain_usa.config import BrainConfig


def test_cmd_mine_invokes_miner(monkeypatch, tmp_path):
    called = {}

    def fake_mine(project_dir, palace_path, **kwargs):
        called["project_dir"] = project_dir
        called["palace_path"] = palace_path

    try:
        from aibrain_usa import miner

        monkeypatch.setattr(miner, "mine", fake_mine)
    except ImportError:
        monkeypatch.setitem(sys.modules, "aibrain_usa.miner", SimpleNamespace(mine=fake_mine))

    monkeypatch.setattr(sys, "argv", ["aibrain-usa", "mine", str(tmp_path)])
    cli.main()

    assert called["project_dir"] == str(tmp_path)
    assert called["palace_path"] == BrainConfig().palace_path


def test_cmd_search_invokes_searcher(monkeypatch):
    called = {}

    def fake_search(query, palace_path, **kwargs):
        called["query"] = query
        called["palace_path"] = palace_path

    try:
        from aibrain_usa import searcher

        monkeypatch.setattr(searcher, "search", fake_search)
    except ImportError:
        monkeypatch.setitem(
            sys.modules, "aibrain_usa.searcher", SimpleNamespace(search=fake_search)
        )

    monkeypatch.setattr(sys, "argv", ["aibrain-usa", "search", "due process"])
    cli.main()

    assert called["query"] == "due process"
    assert called["palace_path"] == BrainConfig().palace_path


def test_cmd_status_invokes_miner_status(monkeypatch, capsys):
    called = {}

    def fake_status(palace_path):
        called["palace_path"] = palace_path

    try:
        from aibrain_usa import miner

        monkeypatch.setattr(miner, "status", fake_status)
    except ImportError:
        monkeypatch.setitem(sys.modules, "aibrain_usa.miner", SimpleNamespace(status=fake_status))

    monkeypatch.setattr(sys, "argv", ["aibrain-usa", "status"])
    cli.main()

    out = capsys.readouterr().out
    assert "not yet implemented" not in out
    assert called["palace_path"] == BrainConfig().palace_path


def test_pyproject_registers_hyphen_and_underscore_scripts():
    pyproject = (Path(__file__).resolve().parents[1] / "pyproject.toml").read_text()
    assert 'aibrain-usa = "aibrain_usa:main"' in pyproject
    assert 'aibrain_usa = "aibrain_usa:main"' in pyproject
