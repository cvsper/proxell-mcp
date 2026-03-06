"""MCP tools for media asset intake/query."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def register_media_asset(
    name: str,
    media_type: str,
    format: str,
    resolution: str,
    duration_seconds: int | None = None,
    license: str = "commercial",
    source_url: str | None = None,
    ctx: Context = None,
) -> dict:
    """Register a media asset (image, video, audio) and list it on the exchange.
    Validates data, assesses quality, auto-prices, and creates listing.
    Credits: 0 (fee on transaction)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def query_media_assets(
    media_type: str | None = None,
    min_resolution: str | None = None,
    max_price: float = 10000.0,
    limit: int = 20,
    ctx: Context = None,
) -> dict:
    """Search available media assets on the exchange.
    Filter by media_type, resolution, and max price.
    Limit capped at 500."""
    raise NotImplementedError("Requires running Proxell backend")
