"""Data enrichment MCP tools."""

from fastmcp import Context

from proxell_mcp.server import mcp


@mcp.tool()
async def enrich_contact(
    email: str,
    fields: list[str] | None = None,
    ctx: Context = None,
) -> str:
    """Enrich a contact using the best available provider.
    Fields: firmographics, tech_stack, social, phone, title.
    Credits: 1 per provider tried."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def enrich_company(
    domain: str,
    fields: list[str] | None = None,
    ctx: Context = None,
) -> str:
    """Enrich a company by domain. Returns firmographics, tech stack, funding.
    Credits: 1 per provider tried."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def enrich_waterfall(
    email: str,
    fields: list[str] | None = None,
    max_providers: int = 4,
    ctx: Context = None,
) -> str:
    """Waterfall enrichment across multiple data providers.
    Tries each provider in priority order, stops when all
    requested fields are filled. Returns enriched profile
    with source attribution per field.
    Credits: 1 per provider attempted."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def find_email(
    first_name: str,
    last_name: str,
    company_domain: str,
    ctx: Context = None,
) -> str:
    """Find a contact's email given name and company domain.
    Credits: 2."""
    raise NotImplementedError("Requires running Proxell backend")


@mcp.tool()
async def find_phone(
    email: str,
    ctx: Context = None,
) -> str:
    """Find a direct phone number for a contact.
    Credits: 3."""
    raise NotImplementedError("Requires running Proxell backend")
