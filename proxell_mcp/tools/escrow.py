"""Escrow and conditional settlement MCP tools."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def escrow_create(
    buyer_agent_id: str,
    seller_agent_id: str,
    amount: float,
    conditions: list[dict],
    transaction_id: str | None = None,
    ctx: Context = None,
) -> dict:
    """ESCROW_CREATE: lock funds with machine-evaluable conditions.
    Amount must be positive. Conditions is a list of dicts with evaluation criteria."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def escrow_status(
    escrow_id: str,
    evidence: dict | None = None,
    ctx: Context = None,
) -> dict:
    """ESCROW_STATUS: evaluate and return escrow status."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def escrow_release(
    escrow_id: str,
    ctx: Context = None,
) -> dict:
    """ESCROW_RELEASE: force evaluation with satisfied evidence."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def escrow_dispute(
    escrow_id: str,
    reason: str,
    ctx: Context = None,
) -> dict:
    """ESCROW_DISPUTE: place escrow into disputed state."""
    raise NotImplementedError("Requires running Proxell backend")
