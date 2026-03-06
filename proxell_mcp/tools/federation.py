"""Federation and cross-exchange MCP tools."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def peer_register(
    name: str,
    endpoint: str,
    public_key: str,
    supported_asset_types: list[str] | None = None,
    ctx: Context = None,
) -> dict:
    """PEER_REGISTER: Register a federated PXP peer exchange.
    Endpoint must be a valid HTTPS URL."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def federated_search(
    asset_type: str,
    filters: dict | None = None,
    include_local: bool = True,
    timeout_ms: int = 5000,
    ctx: Context = None,
) -> dict:
    """PEER_DISCOVER/FEDERATED_SEARCH: Query local + remote exchanges.
    timeout_ms capped at 30000ms (30 seconds)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def federated_transact(
    peer_id: str,
    remote_listing_id: str,
    buyer_agent_id: str,
    max_price: float,
    ctx: Context = None,
) -> dict:
    """FEDERATED_TRANSACT: Initiate a cross-exchange bridge transaction.
    max_price must be positive."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def peer_status(
    peer_id: str,
    ctx: Context = None,
) -> dict:
    """PEER_STATUS: Check health and trust status of a federated peer."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def peer_list(
    status_filter: str | None = None,
    ctx: Context = None,
) -> dict:
    """PEER_LIST: List all registered federated peers with status and trust."""
    raise NotImplementedError("Requires running Proxell backend")
