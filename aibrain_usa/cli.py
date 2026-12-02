#!/usr/bin/env python3
"""
AI Brain — USA · Solo Edition · v2.0.0
The terminal brain — classify → route → specialists, all in one CLI.

Commands:
    aibrain_usa reception               Boot the brain, verify specialists, show recap
    aibrain_usa ask "<question>"        One-shot query — routes to the right specialist
    aibrain_usa chat                    Interactive session — every line is routed
    aibrain_usa recap [-n N]            Show recent-session retrospective memory
    aibrain_usa mine <dir> [--mode M]   Mine project files into the palace
    aibrain_usa init <dir>              Detect rooms from folder structure
    aibrain_usa court "scotus"          Look up a US federal court
    aibrain_usa cite "347 U.S. 483"     Validate Bluebook citation
    aibrain_usa calendar add ...        Add ICS calendar entry
    aibrain_usa update [--quiet]        Pull latest firm code from upstream
    aibrain_usa connect-local [--yes]   Install Ollama + Qwen3 + write config

Engine source: github.com/MemPalace/mempalace (MIT)
"""

import argparse
from .update import cmd_update, copy_claude_md_template

WELCOME_BANNER = """
═══════════════════════════════════════════════════════════════════
  AI Brain — USA · Solo Edition · v2.0.0

  Welcome · Bienvenido · 欢迎 · Mabuhay
  Chào mừng · أهلاً وسهلاً · Bienvenue
═══════════════════════════════════════════════════════════════════
  v2.0 = terminal brain wired end-to-end (reception · ask · chat · recap)
  CURRENCY: ABA Opinion 512 · TCJA Sunset · NextGen Bar · UCC Art 12
═══════════════════════════════════════════════════════════════════
"""


def cmd_init(args):
    print("init:", args.dir)

    # Seed CLAUDE.md template into the user's project root (preserves existing).
    try:
        copy_claude_md_template(args.dir)
    except Exception as _e:
        print(f"  (CLAUDE.md seed skipped: {_e})")


def cmd_mine(args):
    from .config import BrainConfig
    from .miner import mine

    palace_path = getattr(args, "palace", None) or BrainConfig().palace_path
    mine(
        project_dir=args.dir,
        palace_path=palace_path,
        wing_override=getattr(args, "wing", None),
        limit=getattr(args, "limit", 0),
        dry_run=getattr(args, "dry_run", False),
    )


def cmd_search(args):
    from .config import BrainConfig
    from .searcher import search

    palace_path = getattr(args, "palace", None) or BrainConfig().palace_path
    search(
        query=args.query,
        palace_path=palace_path,
        wing=getattr(args, "wing", None),
        room=getattr(args, "room", None),
        n_results=getattr(args, "results", 5),
    )


def cmd_status(args):
    from .config import BrainConfig
    from .miner import status

    palace_path = getattr(args, "palace", None) or BrainConfig().palace_path
    status(palace_path=palace_path)


def cmd_court(args):
    from aibrain_usa.mcp_tools.usa_court_lookup import usa_court_lookup
    import json

    result = usa_court_lookup(args.query)
    print(json.dumps(result, indent=2))


def cmd_cite(args):
    from aibrain_usa.mcp_tools.usa_citation_validator import usa_citation_validator
    import json

    result = usa_citation_validator(args.citation)
    print(json.dumps(result, indent=2))


def cmd_calendar(args):
    from aibrain_usa.mcp_tools.usa_calendar_sync import usa_calendar_sync
    import json

    result = usa_calendar_sync(
        event_type=args.event_type,
        title=args.title,
        date_str=args.date,
        state=args.state,
        description=getattr(args, "description", "") or "",
        location=getattr(args, "location", "") or "",
    )
    print(json.dumps(result, indent=2))


def cmd_ask(args):
    """One-shot: send a query through the brain (classify → route → agent) and print the answer."""
    from aibrain_usa.brain.repl import run_ask

    query = " ".join(args.query) if isinstance(args.query, list) else str(args.query or "")
    return run_ask(query.strip())


def cmd_chat(args):
    """Interactive terminal session — talk to the brain; it routes each line to a specialist."""
    from aibrain_usa.brain.repl import run_chat

    return run_chat()


def cmd_reception(args):
    """Boot the brain — greet, verify all 6 specialists, turn on retrospective memory, show recap."""
    from aibrain_usa.brain.reception import run_reception

    return run_reception()


def cmd_recap(args):
    """Show the retrospective-memory recap of recent sessions."""
    from aibrain_usa.brain.memory import recap

    print(recap(getattr(args, "n", 5)))
    return 0


def main():
    parser = argparse.ArgumentParser(
        prog="aibrain_usa",
        description="AI Brain — USA · Solo Edition · Federal-focused practice OS",
    )
    sub = parser.add_subparsers(dest="command")

    p_init = sub.add_parser("init")
    p_init.add_argument("dir")

    p_mine = sub.add_parser("mine")
    p_mine.add_argument("dir")
    p_mine.add_argument("--mode", default="projects")

    p_search = sub.add_parser("search")
    p_search.add_argument("query")

    sub.add_parser("status")

    # update — pull latest firm code from upstream (apt-upgrade style)
    p_update = sub.add_parser(
        "update",
        help="Pull the latest firm code, skills, and prompts from upstream (matter data is NEVER touched)",
    )
    p_update.add_argument(
        "--quiet", "-q", action="store_true", help="suppress pip output (errors still print)"
    )

    p_connect = sub.add_parser(
        "connect-local",
        help="One-command setup: install Ollama + download Qwen3 + write config (local-AI, zero cloud)",
    )
    p_connect.add_argument("--yes", "-y", action="store_true", help="skip confirmation prompts")
    p_connect.add_argument("--model", help="override the recommended model (e.g. qwen3:7b)")

    p_court = sub.add_parser("court")
    p_court.add_argument("query")

    p_cite = sub.add_parser("cite")
    p_cite.add_argument("citation")

    p_cal = sub.add_parser("calendar")
    p_cal.add_argument("action", choices=["add"])
    p_cal.add_argument("--event-type", required=True)
    p_cal.add_argument("--title", required=True)
    p_cal.add_argument("--date", required=True)
    p_cal.add_argument("--state")
    p_cal.add_argument("--description")
    p_cal.add_argument("--location")

    # ask — one-shot: route a single query through the brain
    p_ask = sub.add_parser(
        "ask", help="Ask the brain one question — it routes to the right specialist"
    )
    p_ask.add_argument(
        "query",
        nargs="+",
        help='Your question, e.g. "limitation for FDCPA claim filed 12 Jan 2026"',
    )

    # chat — interactive terminal session with the brain
    sub.add_parser(
        "chat", help="Talk to the brain in the terminal — it routes each line to a specialist"
    )

    # reception — the "turn it on" boot: greet + systems-check + memory + recap
    sub.add_parser(
        "reception",
        help="Boot the brain: greet, verify all specialists, turn on memory, show recap",
    )

    # recap — show retrospective-memory of recent sessions
    p_recap = sub.add_parser("recap", help="Show recent-session retrospective memory")
    p_recap.add_argument("-n", type=int, default=5, help="How many recent interactions to show")

    args = parser.parse_args()

    if args.command is None:
        print(WELCOME_BANNER)
        parser.print_help()
        return

    from .connect_local import cmd_connect_local

    dispatch = {
        "init": cmd_init,
        "mine": cmd_mine,
        "search": cmd_search,
        "status": cmd_status,
        "connect-local": cmd_connect_local,
        "court": cmd_court,
        "cite": cmd_cite,
        "calendar": cmd_calendar,
        "update": cmd_update,
        "ask": cmd_ask,
        "chat": cmd_chat,
        "reception": cmd_reception,
        "recap": cmd_recap,
    }
    dispatch[args.command](args)


if __name__ == "__main__":
    main()
