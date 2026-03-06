"""Composable transaction pipeline MCP tools."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def pipeline_create(
    name: str,
    owner_agent_id: str,
    steps: list[dict],
    ctx: Context = None,
) -> dict:
    """PIPELINE_CREATE: define a composable transaction pipeline."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pipeline_status(
    pipeline_id: str,
    ctx: Context = None,
) -> dict:
    """PIPELINE_STATUS: fetch pipeline and latest execution status."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def pipeline_step(
    pipeline_id: str,
    step_index: int,
    ctx: Context = None,
) -> dict:
    """PIPELINE_STEP: fetch a single pipeline step by index."""
    raise NotImplementedError("Requires running Proxell backend")
