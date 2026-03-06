"""Billing and credit management MCP tools."""

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def credits_balance(
    ctx: Context = None,
) -> str:
    """Get current credit balance for the tenant.
    Credits: 0."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def credits_topup(
    _amount: float,
    _ctx: Context = None,
) -> str:
    """Deprecated direct top-up path.
    Credits: 0."""
    return (
        "Direct credit top-up is disabled for integrity. "
        "Create a Stripe Checkout session via /api/v1/billing/checkout instead."
    )


@mcp.tool()
async def usage_report(
    period: str = "30d",
    ctx: Context = None,
) -> str:
    """Get credit usage report broken down by tool, agent, and campaign.
    Credits: 0."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def invoice_get(
    invoice_id: str | None = None,
    ctx: Context = None,
) -> str:
    """Get invoice details. If no ID, returns latest invoice.
    Credits: 0."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def api_usage(
    ctx: Context = None,
) -> str:
    """Check your API usage quota (daily/monthly limits and current usage).
    Credits: 0."""
    raise NotImplementedError("Requires running Proxell backend")
