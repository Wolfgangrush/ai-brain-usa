"""Tests for the JSON-RPC MCP server."""

import json

from aibrain_usa.mcp_server import TOOL_SCHEMAS, handle_request


def test_tools_list_includes_name_for_every_tool():
    resp = handle_request({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
    tools = resp["result"]["tools"]
    assert len(tools) == len(TOOL_SCHEMAS)
    names = set()
    for tool in tools:
        assert "name" in tool and tool["name"]
        assert "description" in tool
        assert "inputSchema" in tool
        names.add(tool["name"])
    assert names == set(TOOL_SCHEMAS.keys())


def test_tools_call_executes_listed_tool():
    resp = handle_request(
        {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {"name": "usa_court_lookup", "arguments": {"query": "scotus"}},
        }
    )
    payload = json.loads(resp["result"]["content"][0]["text"])
    assert payload["found"] is True
    assert payload["enum"] == "SCOTUS"
