"""Analytics and reporting MCP tools."""

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def funnel_stats(
    period: str = "7d",
    asset_type: str | None = None,
    ctx: Context = None,
) -> str:
    """Get lead funnel statistics (discovery -> enrichment -> scoring -> exchange -> outreach).
    Period: 1d, 7d, 30d, 90d.
    Optional asset_type filter: lead, dataset, etc.
    Credits: 0 (included)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def roi_report(
    campaign_id: str | None = None,
    period: str = "30d",
    ctx: Context = None,
) -> str:
    """Calculate ROI for campaigns or overall platform usage.
    Credits: 0 (included)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def conversion_track(
    lead_id: str,
    event: str,
    value: float | None = None,
    ctx: Context = None,
) -> str:
    """Track a conversion event for a lead (meeting booked, deal closed, etc).
    Credits: 0 (included)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pipeline_health(
    ctx: Context = None,
) -> str:
    """Check overall pipeline health metrics and anomaly detection.
    Credits: 0 (included)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pxp_network_stats(
    ctx: Context = None,
) -> str:
    """PXP network statistics: total transactions across all asset types,
    active asset types count, network credit volume, and per-type breakdown.
    Credits: 0 (included)."""
    raise NotImplementedError("Requires running Proxell backend")
