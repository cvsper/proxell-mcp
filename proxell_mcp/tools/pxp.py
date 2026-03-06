"""PXP/1.0 -- Proxell Exchange Protocol tools.

Agent-facing protocol for discovering, quoting, negotiating,
transacting, and settling any digital asset on the exchange.
"""

from fastmcp import Context

from proxell_mcp.server import mcp
from proxell_mcp.tools._context import get_tenant_id
from proxell_mcp.tools.errors import instructive_error


def _ok(verb: str, data: dict) -> dict:
    return {
        "ok": True,
        "protocol": "PXP",
        "version": "1.0",
        "verb": verb,
        "data": data,
    }


def _error(
    verb: str,
    error_code: str,
    message: str,
    retryable: bool = False,
    details: dict | None = None,
) -> dict:
    payload = instructive_error(
        verb=verb,
        code=error_code,
        message=message,
        retryable=retryable,
    )
    if details and "fix" in details:
        payload["fix"] = details["fix"]
    if details and "related_tools" in details:
        payload["related_tools"] = details["related_tools"]
    if details:
        payload["details"] = details
    return payload


@mcp.tool()
async def pxp_discover(
    asset_type: str | None = None,
    ctx: Context = None,
) -> dict:
    """PXP/1.0 DISCOVER: Find available asset types and marketplace stats.
    Returns registered asset types, active listing counts, and price ranges."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_quote(
    asset_type: str,
    asset_data: dict,
    exclusivity: str = "shared",
    ctx: Context = None,
) -> dict:
    """PXP/1.0 QUOTE: Get a price quote without listing. Dry-run pricing.
    Returns quality assessment and price breakdown."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_quote_listing(
    listing_id: str,
    ctx: Context = None,
) -> dict:
    """PXP/1.0 QUOTE_LISTING: Persist a quote against an active listing."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_reserve(
    quote_id: str,
    ctx: Context = None,
) -> dict:
    """PXP/1.0 RESERVE: Convert an open quote into an active reservation."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_quote_status(
    quote_id: str,
    ctx: Context = None,
) -> dict:
    """PXP/1.0 QUOTE_STATUS: Fetch the current state of a persisted listing quote."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_reservation_status(
    reservation_id: str,
    ctx: Context = None,
) -> dict:
    """PXP/1.0 RESERVATION_STATUS: Fetch the current state of a reservation."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_negotiate(
    listing_id: str,
    offer_price: float,
    negotiation_id: str | None = None,
    action: str = "offer",
    ctx: Context = None,
) -> dict:
    """PXP/1.0 NEGOTIATE: Multi-round negotiation on a listing.

    Actions:
      - offer   : Start a new negotiation or counter on an existing one.
      - accept  : Accept the current offer (ends negotiation).
      - reject  : Reject the negotiation outright (ends negotiation).

    If negotiation_id is provided, operates on that negotiation.
    Otherwise, starts a new one for the listing.

    Returns negotiation state with strategy suggestions."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_negotiation_status(
    negotiation_id: str,
    ctx: Context = None,
) -> dict:
    """PXP/1.0 NEGOTIATION STATUS: Check state of an active negotiation.
    Returns full history, current round, and strategy suggestions."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_transact(
    listing_id: str,
    max_price: float,
    reservation_id: str | None = None,
    idempotency_key: str | None = None,
    ctx: Context = None,
) -> dict:
    """PXP/1.0 TRANSACT: Execute purchase. Holds credits, transfers asset, settles.
    Returns transaction receipt with delivery access."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_receipt(
    transaction_id: str,
    ctx: Context = None,
) -> dict:
    """PXP/1.0 RECEIPT: Get transaction receipt with delivery access credentials.
    Only available to the buyer of a completed transaction."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_acknowledge(
    transaction_id: str,
    idempotency_key: str | None = None,
    ctx: Context = None,
) -> dict:
    """PXP/1.0 ACKNOWLEDGE: Buyer acknowledges successful delivery."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_dispute(
    transaction_id: str,
    reason: str,
    dispute_payload: dict | None = None,
    idempotency_key: str | None = None,
    ctx: Context = None,
) -> dict:
    """PXP/1.0 DISPUTE: Buyer opens a dispute against a transaction."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_resolve_dispute(
    dispute_id: str,
    resolution: str,
    ctx: Context = None,
) -> dict:
    """PXP/1.0 RESOLVE_DISPUTE: Resolve a dispute and update transaction state."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_status(ctx: Context = None) -> dict:
    """PXP/1.0 STATUS: Protocol version, supported asset types, network stats."""
    raise NotImplementedError("Requires running Proxell backend")
