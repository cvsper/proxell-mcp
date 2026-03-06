"""MCP tools for API asset intake/query."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def register_api_asset(
    name: str,
    base_url: str,
    auth_type: str,
    rate_limit_rpm: int = 100,
    endpoints: list[str] | None = None,
    description: str | None = None,
    documentation_url: str | None = None,
    uptime_sla: float | None = None,
    pricing_model: str | None = None,
    exclusivity: str = "shared",
    ctx: Context = None,
) -> dict:
    """Register an API asset and list it on the exchange.
    Validates data, assesses quality, auto-prices, and creates listing.
    Credits: 0 (fee on transaction)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def query_api_assets(
    auth_type: str | None = None,
    min_rate_limit: int | None = None,
    max_price: float = 10000.0,
    limit: int = 20,
    ctx: Context = None,
) -> dict:
    """Search available API assets on the exchange.
    Filter by auth_type, minimum rate limit, and max price.
    Limit capped at 500."""
    raise NotImplementedError("Requires running Proxell backend")
