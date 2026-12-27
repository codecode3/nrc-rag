"""Local MCP server: gives Claude Code the search_regulations tool in any folder. Test version, no login."""
from pathlib import Path

from mcp.server.mcpserver import MCPServer

import rag

# Same answer rules as CLAUDE.md, which Claude Code only loads inside this folder
rules = (Path(__file__).parent / "CLAUDE.md").read_text().split("To answer a regulation question:\n")[1]
command = '`.venv/bin/python rag.py search "<question>"`'
assert command in rules, "CLAUDE.md changed: update the command here"
rules = "To answer a question about U.S. nuclear (NRC) regulations:\n" + rules.replace(command, "the search_regulations tool")

server = MCPServer("nrc", instructions=rules)


# Plain text once, not repeated as JSON. alwaysLoad: Claude Code sees the tool's inputs from the start
@server.tool(structured_output=False, meta={"anthropic/alwaysLoad": True})
def search_regulations(question: str) -> str:
    """Search the text of 10 CFR Parts 20 (radiation protection), 50 (reactor licensing) and 52 (combined
    licenses, early site permits, design certifications). Returns the 8 best passages, each paragraph with
    its citation. Phrase the question in regulatory terms, or name a section such as 50.46."""
    return rag.report(question)


if __name__ == "__main__":
    rag.loaded()  # load the model once, so every search is fast
    server.run(transport="streamable-http", host="127.0.0.1", port=8765)  # this computer only
