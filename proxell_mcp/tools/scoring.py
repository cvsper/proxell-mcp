"""Lead scoring MCP tools."""

from fastmcp import Context

from proxell_mcp.server import mcp
from proxell_mcp.tools._context import MAX_BATCH_SIZE


@mcp.tool()
async def score_lead(
    lead_id: str,
    ctx: Context = None,
) -> str:
    """Score a lead using ML model + rule-based features. Updates the lead's score in DB.
    Credits: 0.5."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def score_explain(
    lead_id: str,
    ctx: Context = None,
) -> str:
    """Explain why a lead received its score. Shows feature breakdown.
    Credits: 0.5."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def predict_conversion(
    lead_id: str,
    ctx: Context = None,
) -> str:
    """Predict conversion probability and optimal next action.
    Credits: 0.5."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def score_batch(
    lead_ids: list[str],
    ctx: Context = None,
) -> str:
    """Score multiple leads in batch. More efficient than individual scoring.
    Maximum 200 leads per call. Credits: 0.5 per lead."""
    raise NotImplementedError("Requires running Proxell backend")
