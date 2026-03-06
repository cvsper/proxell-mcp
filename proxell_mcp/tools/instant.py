"""One-call convenience tools for fast trading flows."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def exchange_instant(
    asset_type: str,
    max_price: float = 100.0,
    min_quality: float = 0.0,
    prefer: str = "best_quality",
    limit: int = 1,
    ctx: Context = None,
) -> dict:
    """Buy matching assets in one call. Limit capped at 50 per call.
    Preference options: best_quality (default), cheapest, best_value."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def list_and_price(
    asset_type: str,
    data: dict,
    exclusivity: str = "shared",
    auto_list: bool = True,
    ctx: Context = None,
) -> dict:
    """Validate, assess, price, and optionally list in one call."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def exchange_batch(
    operations: list[dict],
    ctx: Context = None,
) -> dict:
    """Execute multiple list/buy/quote operations in one call."""
    raise NotImplementedError("Requires running Proxell backend")
