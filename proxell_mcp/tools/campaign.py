"""Campaign and outreach sequence MCP tools."""

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def sequence_create(
    lead_id: str,
    campaign_id: str,
    ctx: Context = None,
) -> str:
    """Create a new outreach sequence for a lead in a campaign.
    Credits: 1."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def step_add(
    campaign_id: str,
    channel: str,
    template: str,
    delay_hours: int = 24,
    subject: str | None = None,
    ctx: Context = None,
) -> str:
    """Add a step to a campaign sequence.
    Channels: email, linkedin, phone, sms.
    Credits: 0."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def campaign_execute(
    campaign_id: str,
    ctx: Context = None,
) -> str:
    """Execute pending steps across all active sequences in a campaign.
    Respects compliance checks and send windows.
    Credits: 1 per action executed."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def campaign_pause(
    campaign_id: str,
    ctx: Context = None,
) -> str:
    """Pause all active sequences in a campaign.
    Credits: 0."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def reply_handle(
    sequence_id: str,
    reply_text: str,
    ctx: Context = None,
) -> str:
    """Process a reply to an outreach sequence. Classifies intent and routes.
    Credits: 0.5."""
    raise NotImplementedError("Requires running Proxell backend")
