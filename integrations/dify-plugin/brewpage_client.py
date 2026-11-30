"""BrewPage REST client: documented /api/html, /api/files and /api/publications shapes only."""

from __future__ import annotations

import re
from typing import Any
from urllib.parse import urlsplit

import requests

VERSION = "0.1.0"
API = "https://brewpage.app/api"
USER_AGENT = f"brewpage-dify/{VERSION} (+https://brewpage.app)"
TIMEOUT = (10, 60)
EXTENSIONS = {"html": ".html", "markdown": ".md"}
VISIBILITIES = ("private", "public")
CONTROL = re.compile(r"[\x00-\x1f\x7f]")


class BrewPageError(Exception):
    pass


def _blank(value: Any) -> bool:
    return value is None or str(value).strip() == ""


def _token(owner_token: Any) -> str:
    token = "" if _blank(owner_token) else str(owner_token).strip()
    if CONTROL.search(token):
        raise BrewPageError("The owner token contains invalid characters.")
    return token


def _headers(owner_token: Any) -> dict[str, str]:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    token = _token(owner_token)
    if token:
        headers["X-Owner-Token"] = token
    return headers


def _params(visibility: Any, ttl: Any) -> dict[str, str]:
    choice = "private" if _blank(visibility) else str(visibility).strip()
    if choice not in VISIBILITIES:
        raise BrewPageError("Visibility must be private or public.")
    params = {"ns": "public"} if choice == "public" else {}
    if not _blank(ttl):
        days = str(ttl).strip().removesuffix(".0")
        if not re.fullmatch(r"[0-9]{1,2}", days) or not 1 <= int(days) <= 90:
            raise BrewPageError("Lifetime must be a whole number of days from 1 to 90.")
        params["ttl"] = str(int(days))
    return params


def _error(response: requests.Response) -> BrewPageError:
    try:
        body = response.json()
    except ValueError:
        body = {}
    body = body if isinstance(body, dict) else {}
    message = body.get("message") if isinstance(body.get("message"), str) else ""
    text = f"BrewPage answered HTTP {response.status_code}"
    if message:
        text += f": {message}"
    if response.status_code == 429:
        wait = body.get("retryAfterSeconds") or response.headers.get("Retry-After")
        text += f" Try again in {wait} seconds." if wait else " Try again later."
    return BrewPageError(text)


def _send(method: str, path: str, owner_token: Any, **kwargs: Any) -> dict[str, Any]:
    try:
        response = requests.request(
            method,
            API + path,
            headers=_headers(owner_token),
            timeout=TIMEOUT,
            allow_redirects=False,
            **kwargs,
        )
    except requests.RequestException as err:
        raise BrewPageError(f"Could not reach BrewPage: {type(err).__name__}.") from err
    if response.status_code >= 300:
        raise _error(response)
    try:
        body = response.json()
    except ValueError as err:
        raise BrewPageError("BrewPage returned an unexpected answer.") from err
    if not isinstance(body, dict):
        raise BrewPageError("BrewPage returned an unexpected answer.")
    return body


def _brewpage_url(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    parts = urlsplit(value)
    host = parts.hostname or ""
    return parts.scheme == "https" and (host == "brewpage.app" or host.endswith(".brewpage.app"))


def result(body: dict[str, Any]) -> dict[str, Any]:
    """Maps a 2xx publish answer to the tool output; a missing or foreign link is an error."""
    link = body.get("link")
    if not _brewpage_url(link):
        raise BrewPageError("BrewPage returned an answer without a link.")
    notices = body.get("notices") if isinstance(body.get("notices"), list) else []
    action = (body.get("result") or {}).get("action") if isinstance(body.get("result"), dict) else None
    manage_url = body.get("manageUrl")
    return {
        "link": link,
        "manage_url": manage_url if _brewpage_url(manage_url) else "",
        "id": body.get("id") or "",
        "visibility": "public" if body.get("access") == "public" else "private",
        "expires_at": body.get("expiresAt") or "",
        "owner_token": body.get("ownerToken") or "",
        "reused_existing": action == "merged",
        "notices": " ".join(n["message"] for n in notices if isinstance(n, dict) and isinstance(n.get("message"), str)),
    }


def title_filename(title: Any, fmt: str) -> str | None:
    """API filename rule: 4-200 chars, no path separators or control characters."""
    if _blank(title):
        return None
    clean = " ".join(CONTROL.sub(" ", re.sub(r"[\\/]", " ", str(title))).split())[:190].strip()
    if len(clean) < 4:
        raise BrewPageError("Title must be at least 4 characters long.")
    extension = EXTENSIONS[fmt]
    return clean if clean.lower().endswith(extension) else clean + extension


def publish_page(
    content: Any,
    fmt: Any = "html",
    title: Any = None,
    visibility: Any = None,
    ttl: Any = None,
    owner_token: Any = None,
) -> dict[str, Any]:
    chosen = "html" if _blank(fmt) else str(fmt).strip()
    if chosen not in EXTENSIONS:
        raise BrewPageError("Format must be html or markdown.")
    if not isinstance(content, str) or content.strip() == "":
        raise BrewPageError("Content is empty. Pass the HTML or Markdown to publish.")
    payload: dict[str, Any] = {"content": content, "format": chosen}
    filename = title_filename(title, chosen)
    if filename:
        payload["filename"] = filename
    body = _send("POST", "/html", owner_token, params=_params(visibility, ttl), json=payload)
    return result(body)


def upload_file(
    data: bytes,
    filename: Any,
    mime_type: Any = None,
    visibility: Any = None,
    ttl: Any = None,
    owner_token: Any = None,
) -> dict[str, Any]:
    if not data:
        raise BrewPageError("The file is empty.")
    name = "" if _blank(filename) else CONTROL.sub("_", re.sub(r"[\\/]", "_", str(filename))).strip()
    files = {"file": (name or "upload", data, str(mime_type or "application/octet-stream"))}
    body = _send("POST", "/files", owner_token, params=_params(visibility, ttl), files=files)
    return result(body)


def check_owner_token(owner_token: Any) -> None:
    """Blank passes; a revoked or expired token gets 403 from GET /api/publications."""
    if not _token(owner_token):
        return
    _send("GET", "/publications", owner_token, params={"limit": 1})


def summary(out: dict[str, Any]) -> str:
    """Chat-facing text: link, private manage link, expiry, notices; the owner token stays in variables."""
    lines = [f"Published on BrewPage: {out['link']}"]
    if out["manage_url"]:
        lines.append(f"Manage link (private, give it only to the owner): {out['manage_url']}")
    if out["expires_at"]:
        lines.append(f"Expires: {out['expires_at']}")
    if out["notices"]:
        lines.append(f"Notices: {out['notices']}")
    return "\n".join(lines)
