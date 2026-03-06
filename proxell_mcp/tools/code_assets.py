"""MCP tools for code asset intake/query."""

from __future__ import annotations

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def register_code_asset(
    name: str,
    language: str,
    repository_url: str,
    license: str,
    lines_of_code: int,
    test_coverage: float | None = None,
    stars: int | None = None,
    ctx: Context = None,
) -> dict:
    """Register a code/repository asset and list it on the exchange.
    Validates data, assesses quality, auto-prices, and creates listing.
    Credits: 0 (fee on transaction)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def query_code_assets(
    language: str | None = None,
    min_coverage: float | None = None,
    max_price: float = 10000.0,
    limit: int = 20,
    ctx: Context = None,
) -> dict:
    """Search available code assets on the exchange.
    Filter by language, minimum test coverage, and max price.
    Limit capped at 500."""
    raise NotImplementedError("Requires running Proxell backend")
