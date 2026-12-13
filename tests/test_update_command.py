"""`update` must replace the installed code even when the version number is unchanged.

A plain `pip install --upgrade <git url>` is a no-op when the installed version equals the
repository's version, so `update` printed success while installing nothing.
"""

from argparse import Namespace

from aibrain_usa.update import REPO_URL, cmd_update


def _capture(monkeypatch, codes):
    calls = []
    codes = list(codes)

    def fake_call(cmd):
        calls.append(cmd)
        return codes.pop(0) if codes else 0

    monkeypatch.setattr("subprocess.call", fake_call)
    return calls


def test_update_force_reinstalls_package_then_checks_dependencies(monkeypatch):
    calls = _capture(monkeypatch, [0, 0])
    assert cmd_update(Namespace(quiet=False)) == 0
    assert len(calls) == 2
    first, second = calls
    assert REPO_URL in first and "--force-reinstall" in first and "--no-deps" in first
    assert REPO_URL in second and "--no-deps" not in second and "--force-reinstall" not in second


def test_update_stops_and_reports_failure_when_reinstall_fails(monkeypatch):
    calls = _capture(monkeypatch, [1])
    assert cmd_update(Namespace(quiet=False)) == 1
    assert len(calls) == 1
