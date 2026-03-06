"""Instructive error payloads for MCP tools."""

from __future__ import annotations


def instructive_error(
    verb: str,
    code: str,
    message: str,
    fix: str | None = None,
    related_tools: list[str] | None = None,
    example: str | None = None,
    retryable: bool = False,
    details: dict | None = None,
) -> dict:
    payload = {
        "ok": False,
        "protocol": "PXP",
        "version": "1.0",
        "verb": verb,
        "error_code": code,
        "message": message,
        "retryable": retryable,
    }
    if fix:
        payload["fix"] = fix
    if related_tools:
        payload["related_tools"] = related_tools
    if example:
        payload["example"] = example
    if details:
        payload["details"] = details
    return payload


COMMON_ERRORS = {
    "unknown_asset_type": lambda asset_type: instructive_error(
        verb="*",
        code="unknown_asset_type",
        message=f"Unknown asset type: '{asset_type}'",
        fix="Valid asset types: lead, dataset, api, model, code, media",
        related_tools=["pxp_what_can_i_trade", "pxp_discover"],
        example="exchange_instant(asset_type='lead', max_price=25)",
    ),
    "missing_auth": lambda: instructive_error(
        verb="*",
        code="authentication_required",
        message="No authentication token provided",
        fix="Set auth_token in MCP metadata or pass a Bearer token from POST /api/auth/token",
    ),
    "price_too_low": lambda price, min_price: instructive_error(
        verb="TRANSACT",
        code="price_below_floor",
        message=f"Offered ${price:.2f} but minimum is ${min_price:.2f}",
        fix=f"Set max_price to at least ${min_price:.2f}",
        retryable=True,
    ),
}
