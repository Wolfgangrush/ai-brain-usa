"""Tests for usa_court_lookup MCP tool — USA v0.1."""

from aibrain_usa.mcp_tools.usa_court_lookup import usa_court_lookup, _fuzzy_match_court


def test_finds_scotus():
    result = usa_court_lookup("scotus")
    assert result["found"] is True
    assert result["tier"] == "apex"
    assert "Supreme Court" in result["display_name"]


def test_finds_ninth_circuit():
    result = usa_court_lookup("ninth circuit")
    assert result["found"] is True
    assert result["enum"] == "FED_CIRCUIT_9"


def test_finds_bankruptcy():
    result = usa_court_lookup("bankruptcy")
    assert result["found"] is True
    assert "Bankruptcy" in result["display_name"]


def test_finds_tax_court():
    result = usa_court_lookup("tax")
    assert result["found"] is True


def test_finds_federal_circuit():
    result = usa_court_lookup("federal circuit")
    assert result["found"] is True


def test_empty_query_returns_error():
    result = usa_court_lookup("")
    assert result["found"] is False
    assert "error" in result


def test_none_query_returns_error():
    result = usa_court_lookup(None)
    assert result["found"] is False


def test_bogus_query_not_found():
    result = usa_court_lookup("xyzzy court of neverland")
    assert result["found"] is False
    assert "hint" in result


def test_fuzzy_match_returns_none_for_empty():
    assert _fuzzy_match_court("") is None


def test_fuzzy_match_returns_none_for_nonsense():
    assert _fuzzy_match_court("xyzzy123") is None


def test_all_13_federal_circuits_have_metadata():
    from aibrain_usa.core.ontology import USCourt
    from aibrain_usa.mcp_tools.usa_court_lookup import _COURT_INFO

    circuit_enums = [c for c in USCourt if c.name.startswith("FED_CIRCUIT_")]
    assert len(circuit_enums) == 13
    for court in circuit_enums:
        assert court in _COURT_INFO, f"Missing _COURT_INFO entry for {court.name}"
        info = _COURT_INFO[court]
        for field in ("name", "location", "tier", "jurisdiction_class", "procedural_code"):
            assert info.get(field), f"Missing {field} for {court.name}"
        assert info["tier"] == "appellate"

    for query in (
        "first circuit",
        "second circuit",
        "third circuit",
        "fourth circuit",
        "fifth circuit",
        "sixth circuit",
        "seventh circuit",
        "eighth circuit",
        "ninth circuit",
        "tenth circuit",
        "eleventh circuit",
        "d.c. circuit",
        "federal circuit",
    ):
        res = usa_court_lookup(query)
        assert res["found"] is True, query
        assert res.get("name"), query
        assert res.get("location"), query
        assert res.get("jurisdiction_class"), query
        assert res.get("procedural_code"), query
