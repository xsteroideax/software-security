"""Week 5 student work: HTML encoding and CSRF protection."""

import html
import hmac


def render_name(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    return html.escape(value, quote=True)


def render_comment(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    return html.escape(value, quote=True)


def allow_post(
    session_cookie: str | None,
    submitted_token: str,
    expected_token: str
) -> bool:
    """Accept only the lab session with a matching secret token."""

    if session_cookie != "abc123":
        return False

    if not submitted_token or not expected_token:
        return False

    return hmac.compare_digest(
        submitted_token.encode("utf-8"),
        expected_token.encode("utf-8")
    )
