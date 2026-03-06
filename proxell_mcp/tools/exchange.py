"""Exchange marketplace MCP tools."""

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def listing_create(
    lead_id: str = None,
    asset_type: str = "lead",
    asset_data: dict = None,
    exclusivity: str = "shared",
    ctx: Context = None,
) -> str:
    """Create a new listing on the exchange.
    Supports both legacy (lead_id) and PXP (asset_type + asset_data) modes.
    Credits: 0 (fee on transaction)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def listing_search(
    min_score: float = 0.0,
    max_price: float = 150.0,
    asset_type: str | None = None,
    industry: str | None = None,
    limit: int = 20,
    ctx: Context = None,
) -> str:
    """Search the exchange for available listings.
    Filter by asset_type, min_score, max_price, industry (leads only).
    Limit capped at 500. Credits: 0."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def asset_types_list(ctx: Context = None) -> str:
    """List all registered asset types with schemas and capabilities."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def bid_place(
    listing_id: str,
    max_bid: float,
    ctx: Context = None,
) -> str:
    """Place a bid on an exchange listing. If price <= max_bid, instant buy.
    Credits: 0 (fee on transaction)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def bid_accept(
    bid_id: str,
    ctx: Context = None,
) -> str:
    """Accept a pending bid on your listing. Triggers settlement.
    Credits: 0."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def transaction_settle(
    transaction_id: str,
    ctx: Context = None,
) -> str:
    """Settle a completed transaction. Transfers credits and asset data.
    Credits: 0 (10% platform fee applied)."""
    raise NotImplementedError("Requires running Proxell backend")
