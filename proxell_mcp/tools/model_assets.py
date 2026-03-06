"""MCP tools for model asset intake/query."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def register_model_asset(
    name: str,
    framework: str,
    task: str,
    parameters: int,
    accuracy: float,
    license: str,
    model_size_mb: float | None = None,
    inference_latency_ms: float | None = None,
    ctx: Context = None,
) -> dict:
    """Register a machine learning model asset and list it on the exchange.
    Validates data, assesses quality, auto-prices, and creates listing.
    Credits: 0 (fee on transaction)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def query_model_assets(
    framework: str | None = None,
    min_accuracy: float | None = None,
    max_price: float = 10000.0,
    limit: int = 20,
    ctx: Context = None,
) -> dict:
    """Search available ML model assets on the exchange.
    Filter by framework, minimum accuracy, and max price.
    Limit capped at 500."""
    raise NotImplementedError("Requires running Proxell backend")
