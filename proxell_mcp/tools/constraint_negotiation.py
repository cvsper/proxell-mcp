"""Constraint-based machine negotiation MCP tools."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def negotiate_auto(
    buyer_constraints: dict,
    seller_constraints: dict,
    asset_type: str,
    listing_id: str,
    max_rounds: int = 50,
    ctx: Context = None,
) -> dict:
    """NEGOTIATE_AUTO: run fast constraint-based machine negotiation.
    max_rounds capped at 200."""
    raise NotImplementedError("Requires running Proxell backend")
