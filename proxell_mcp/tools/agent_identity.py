"""Agent identity and wallet MCP tools."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def register_agent(
    name: str,
    agent_type: str = "autonomous",
    capabilities: list[str] | None = None,
    ctx: Context = None,
) -> dict:
    """REGISTER_AGENT: Create a portable agent identity wallet."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def agent_profile(agent_id: str, ctx: Context = None) -> dict:
    """AGENT_PROFILE: Read an agent identity profile."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def agent_wallet(agent_id: str, ctx: Context = None) -> dict:
    """AGENT_WALLET: Export a signed portable wallet credential."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def verify_agent_wallet(wallet: dict, ctx: Context = None) -> dict:
    """Verify a signed portable agent wallet payload."""
    raise NotImplementedError("Requires running Proxell backend")
