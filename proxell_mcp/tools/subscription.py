"""Subscription and metered billing MCP tools."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def subscribe(
    buyer_agent_id: str,
    listing_id: str,
    billing_model: str,
    price_per_unit: float,
    max_spend: float,
    seller_agent_id: str | None = None,
    ctx: Context = None,
) -> dict:
    """SUBSCRIBE: create a metered subscription.
    billing_model options: per_unit, flat_rate, tiered.
    price_per_unit and max_spend must be positive."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def meter_usage(
    subscription_id: str,
    units: int,
    metadata: dict | None = None,
    ctx: Context = None,
) -> dict:
    """METER_USAGE: record usage for a subscription. Units must be positive."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def subscription_status(subscription_id: str, ctx: Context = None) -> dict:
    """SUBSCRIPTION_STATUS: read current spend/state."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def unsubscribe(subscription_id: str, ctx: Context = None) -> dict:
    """UNSUBSCRIBE: cancel an active subscription."""
    raise NotImplementedError("Requires running Proxell backend")
