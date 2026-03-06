"""Dataset vertical MCP tools."""

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def dataset_register(
    name: str,
    description: str,
    format: str,
    columns: list[dict],
    row_count: int,
    preview: list[dict] | None = None,
    tags: list[str] | None = None,
    download_url: str | None = None,
    exclusivity: str = "shared",
    ctx: Context = None,
) -> str:
    """Register a dataset asset and list it on the exchange.
    Validates schema, assesses quality, auto-prices, and creates listing.
    Credits: 0 (fee on transaction)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def dataset_search(
    tags: list[str] | None = None,
    format: str | None = None,
    min_rows: int | None = None,
    max_price: float = 5000.0,
    limit: int = 20,
    ctx: Context = None,
) -> str:
    """Search available datasets on the exchange.
    Filter by tags, format, minimum row count, and max price.
    Limit capped at 500."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def dataset_preview(
    listing_id: str,
    ctx: Context = None,
) -> str:
    """Get preview data (first 5 rows) of a listed dataset before purchase."""
    raise NotImplementedError("Requires running Proxell backend")
