"""Proxell MCP Server — PXP/1.0 protocol implementation.

This module initializes the FastMCP server and registers all 93 tools
across the Proxell Exchange Protocol (PXP) surface area.

The server connects to a running Proxell backend instance for
database access, service orchestration, and transaction settlement.
"""

from fastmcp import FastMCP

from proxell_mcp.config import settings  # noqa: F401

mcp = FastMCP(
    "Proxell",
    version="0.1.0",
)

# ── Tool modules ──────────────────────────────────────────────────────
# Each module registers its tools with the `mcp` instance on import.

from proxell_mcp.tools import lead_intake  # noqa: E402, F401
from proxell_mcp.tools import lead_query  # noqa: E402, F401
from proxell_mcp.tools import enrichment  # noqa: E402, F401
from proxell_mcp.tools import scoring  # noqa: E402, F401
from proxell_mcp.tools import exchange  # noqa: E402, F401
from proxell_mcp.tools import campaign  # noqa: E402, F401
from proxell_mcp.tools import compliance  # noqa: E402, F401
from proxell_mcp.tools import analytics  # noqa: E402, F401
from proxell_mcp.tools import billing  # noqa: E402, F401
from proxell_mcp.tools import pxp  # noqa: E402, F401
from proxell_mcp.tools import datasets  # noqa: E402, F401
from proxell_mcp.tools import instant  # noqa: E402, F401
from proxell_mcp.tools import awareness  # noqa: E402, F401
from proxell_mcp.tools import pipelines  # noqa: E402, F401
from proxell_mcp.tools import agent_identity  # noqa: E402, F401
from proxell_mcp.tools import federation  # noqa: E402, F401
from proxell_mcp.tools import pipeline  # noqa: E402, F401
from proxell_mcp.tools import escrow  # noqa: E402, F401
from proxell_mcp.tools import subscription  # noqa: E402, F401
from proxell_mcp.tools import constraint_negotiation  # noqa: E402, F401
from proxell_mcp.tools import api_assets  # noqa: E402, F401
from proxell_mcp.tools import code_assets  # noqa: E402, F401
from proxell_mcp.tools import model_assets  # noqa: E402, F401
from proxell_mcp.tools import media_assets  # noqa: E402, F401
