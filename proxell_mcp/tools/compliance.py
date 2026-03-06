"""Compliance and GDPR MCP tools."""

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def consent_verify(
    lead_id: str,
    channel: str,
    geography: str | None = None,
    ctx: Context = None,
) -> str:
    """Verify consent status for contacting a lead via channel.
    Checks CAN-SPAM, GDPR, CCPA, TCPA as applicable.
    Credits: 0 (included)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def suppression_check(
    email: str,
    ctx: Context = None,
) -> str:
    """Check if an email is on any suppression list.
    Credits: 0 (included)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def gdpr_request(
    email: str,
    request_type: str,
    details: str | None = None,
    ctx: Context = None,
) -> str:
    """Handle GDPR data subject requests.
    Types: access, erasure, portability, rectification.
    For rectification, pass details as a JSON string of fields to update,
    e.g. '{"first_name": "Jane", "last_name": "Smith"}'.
    Credits: 0 (included)."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def audit_trail(
    lead_id: str | None = None,
    agent_id: str | None = None,
    action_type: str | None = None,
    limit: int = 50,
    ctx: Context = None,
) -> str:
    """Query the compliance audit trail. Limit capped at 500.
    Credits: 0 (included)."""
    raise NotImplementedError("Requires running Proxell backend")
