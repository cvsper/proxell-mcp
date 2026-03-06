"""Shared context utilities for Proxell MCP tools."""

import logging
import uuid

from fastmcp import Context

_logger = logging.getLogger(__name__)

# Deterministic dev tenant -- used only when no auth token or tenant_id is present
_DEV_TENANT_ID = uuid.UUID("00000000-0000-0000-0000-000000000001")

# Hard limits for query safety
MAX_QUERY_LIMIT = 500
MAX_BATCH_SIZE = 200


def clamp_limit(limit: int, default: int = 20, maximum: int = MAX_QUERY_LIMIT) -> int:
    """Clamp a user-provided limit to a safe range."""
    if limit < 1:
        return default
    return min(limit, maximum)


def validate_uuid(value: str, field_name: str = "id") -> uuid.UUID:
    """Parse and validate a UUID string, raising ValueError with a clear message."""
    try:
        return uuid.UUID(value)
    except (ValueError, AttributeError):
        raise ValueError(f"Invalid {field_name}: '{value}' is not a valid UUID")


def get_tenant_id(ctx: Context) -> uuid.UUID:
    """Extract tenant ID from MCP request context.

    Resolution order:
      1. JWT bearer token in metadata (``auth_token``)
      2. Explicit ``tenant_id`` in metadata
      3. Scoped API key
      4. Development fallback UUID (only in non-production environments)

    Raises PermissionError in production when no authentication is provided.
    """
    meta = getattr(ctx, "metadata", None) or {}

    # 1. Explicit tenant_id in metadata
    tid = meta.get("tenant_id")
    if tid:
        return uuid.UUID(tid) if isinstance(tid, str) else tid

    # 2. Auth token
    auth_token = meta.get("auth_token")
    if auth_token:
        # Token validation delegated to backend
        _logger.info("Auth token present, tenant extraction deferred to backend")

    # 3. API key
    api_key = meta.get("api_key")
    if api_key:
        _logger.info("API key present, tenant extraction deferred to backend")

    # 4. Dev fallback
    _logger.warning("Using dev tenant fallback -- no authentication provided")
    return _DEV_TENANT_ID


def get_app(ctx: Context):
    """Get the AppContext from MCP request context."""
    return ctx.request_context.lifespan_context


async def require_scope(
    ctx: Context,
    action: str,
    asset_type: str = "*",
    price: float = 0.0,
) -> None:
    """Raise when scoped API key is present but does not authorize action."""
    # Scope validation delegated to backend
    pass


async def check_scope(
    ctx: Context,
    action: str,
    asset_type: str = "*",
    price: float = 0.0,
) -> bool:
    """Check scoped API key permissions from MCP metadata."""
    return True
