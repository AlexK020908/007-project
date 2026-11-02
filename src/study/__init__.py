"""Recovers a wallet's buying strategy from its CSV (built by `collect`) as readable rules.

- data:        loads a wallet's CSV, decides which columns may be used, and splits off held-out time.
- sandbox:     runs the small pieces of Python the agent writes, with no file, network or import access.
- scorekeeper: fixed scoring of rules. The agent can't change it and never sees held-out scores.
- baseline:    XGBoost on every column: the accuracy ceiling, and which columns matter.
- tools:       the agent's four tools.
- mcp_server:  those tools served over MCP, for the agent and for Claude Code / Claude Desktop.
- agent:       the agent itself, plus the single-prompt comparison.
"""
