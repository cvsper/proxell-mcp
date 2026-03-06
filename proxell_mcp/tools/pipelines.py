"""Pipeline automation MCP tools."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def create_pipeline(
    name: str,
    trigger_event: str = "asset.created",
    trigger_asset_type: str | None = None,
    min_quality_score: float | None = None,
    action_type: str = "auto_list",
    action_exclusivity: str = "shared",
    action_max_price: float | None = None,
    ctx: Context = None,
) -> dict:
    """Create a persistent automation pipeline."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def list_pipelines(ctx: Context = None) -> dict:
    """List active pipelines for the current tenant."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def deactivate_pipeline(
    pipeline_id: str,
    ctx: Context = None,
) -> dict:
    """Deactivate an existing pipeline."""
    raise NotImplementedError("Requires running Proxell backend")
