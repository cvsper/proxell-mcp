"""Situational awareness MCP tools."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def pxp_my_status(ctx: Context = None) -> dict:
    """Get current status for the authenticated tenant."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_explain(transaction_id: str, ctx: Context = None) -> dict:
    """Explain quality, pricing, and compliance context for a transaction."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_what_can_i_trade(ctx: Context = None) -> dict:
    """Discover available asset types and their schemas."""
    raise NotImplementedError("Requires running Proxell backend")
