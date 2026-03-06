"""Lead query MCP tools."""

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def lead_search(
    company_name: str | None = None,
    industry: str | None = None,
    geography: str | None = None,
    lifecycle_stage: str | None = None,
    min_score: float | None = None,
    limit: int = 20,
    ctx: Context = None,
) -> str:
    """Search leads by filters. Returns matching leads.
    Limit capped at 500. Credits: 0.1 per query."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def lead_get(
    lead_id: str,
    ctx: Context = None,
) -> str:
    """Get full details for a specific lead by ID.
    Credits: 0.1."""
    raise NotImplementedError("Requires running Proxell backend")
