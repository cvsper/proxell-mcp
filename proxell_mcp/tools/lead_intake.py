"""Lead intake MCP tools."""

from fastmcp import Context

from proxell_mcp.server import mcp
from proxell_mcp.tools._context import MAX_BATCH_SIZE


@mcp.tool()
async def lead_create(
    email: str,
    first_name: str | None = None,
    last_name: str | None = None,
    company_name: str | None = None,
    company_domain: str | None = None,
    title: str | None = None,
    phone: str | None = None,
    industry: str | None = None,
    geography: str | None = None,
    ctx: Context = None,
) -> str:
    """Create a new lead in the system. Returns the lead ID and summary.
    Credits: 0.5 per lead created."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def lead_bulk_import(
    leads: list[dict],
    ctx: Context = None,
) -> str:
    """Import multiple leads at once. Each dict needs at minimum 'email'.
    Maximum 200 leads per call. Credits: 0.5 per lead."""
    raise NotImplementedError("Requires running Proxell backend")
