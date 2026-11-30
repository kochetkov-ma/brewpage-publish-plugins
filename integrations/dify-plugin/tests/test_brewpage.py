import sys
from pathlib import Path

import pytest
import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import brewpage_client as bp  # noqa: E402
from dify_plugin.file.entities import FileType  # noqa: E402
from dify_plugin.file.file import File  # noqa: E402
from tools.publish_page import PublishPageTool  # noqa: E402
from tools.upload_file import UploadFileTool  # noqa: E402

ANSWER = {
    "id": "Xk3pQ9mT2a",
    "link": "https://brewpage.app/public/Xk3pQ9mT2a",
    "manageUrl": "https://brewpage.app/manage#k=bpm_example",
    "access": "public",
    "expiresAt": "2026-12-15T10:00:00Z",
    "ownerToken": "owner-token-example",
    "result": {"code": "created", "action": "created"},
    "notices": [{"code": "ttl-clamped", "message": "TTL clamped to 30 days."}],
}
OUT = {
    "link": "https://brewpage.app/public/Xk3pQ9mT2a",
    "manage_url": "https://brewpage.app/manage#k=bpm_example",
    "id": "Xk3pQ9mT2a",
    "visibility": "public",
    "expires_at": "2026-12-15T10:00:00Z",
    "owner_token": "owner-token-example",
    "reused_existing": False,
    "notices": "TTL clamped to 30 days.",
}
UA = "brewpage-dify/0.1.0 (+https://brewpage.app)"


class Reply:
    def __init__(self, status, body, headers=None):
        self.status_code, self._body, self.headers = status, body, headers or {}

    def json(self):
        if self._body is None:
            raise ValueError("no json")
        return self._body


@pytest.fixture
def calls(monkeypatch):
    seen = {"reply": Reply(201, ANSWER), "requests": []}

    def fake(method, url, **kwargs):
        seen["requests"].append({"method": method, "url": url, **kwargs})
        return seen["reply"]

    monkeypatch.setattr(requests, "request", fake)
    return seen


@pytest.mark.parametrize(
    "args, expected",
    [
        (
            {"content": "<h1>Hi</h1>"},
            {"params": {}, "json": {"content": "<h1>Hi</h1>", "format": "html"}, "headers": {"User-Agent": UA, "Accept": "application/json"}},
        ),
        (
            {"content": "# Hi", "fmt": "markdown", "title": "Weekly / report", "visibility": "public", "ttl": 7.0, "owner_token": " tok "},
            {
                "params": {"ns": "public", "ttl": "7"},
                "json": {"content": "# Hi", "format": "markdown", "filename": "Weekly report.md"},
                "headers": {"User-Agent": UA, "Accept": "application/json", "X-Owner-Token": "tok"},
            },
        ),
    ],
)
def test_publish_page_sends_documented_request_and_maps_answer(calls, args, expected):
    out = bp.publish_page(**args)
    sent = calls["requests"][0]
    assert (out, sent) == (
        OUT,
        {
            "method": "POST",
            "url": "https://brewpage.app/api/html",
            "headers": expected["headers"],
            "timeout": (10, 60),
            "allow_redirects": False,
            "params": expected["params"],
            "json": expected["json"],
        },
    ), "publish must send the strict /api/html shape and map link plus manageUrl"


@pytest.mark.parametrize(
    "args, reply, message",
    [
        ({"content": "  "}, Reply(201, ANSWER), "Content is empty. Pass the HTML or Markdown to publish."),
        ({"content": "x", "fmt": "pdf"}, Reply(201, ANSWER), "Format must be html or markdown."),
        ({"content": "x", "visibility": "secret"}, Reply(201, ANSWER), "Visibility must be private or public."),
        ({"content": "x", "ttl": 91}, Reply(201, ANSWER), "Lifetime must be a whole number of days from 1 to 90."),
        ({"content": "x", "ttl": 1.5}, Reply(201, ANSWER), "Lifetime must be a whole number of days from 1 to 90."),
        ({"content": "x", "title": "ab"}, Reply(201, ANSWER), "Title must be at least 4 characters long."),
        ({"content": "x", "owner_token": "a\nb"}, Reply(201, ANSWER), "The owner token contains invalid characters."),
        ({"content": "x"}, Reply(403, {"message": "Upload refused"}), "BrewPage answered HTTP 403: Upload refused"),
        ({"content": "x"}, Reply(429, {"message": "Slow down", "retryAfterSeconds": 30}), "BrewPage answered HTTP 429: Slow down Try again in 30 seconds."),
        ({"content": "x"}, Reply(302, None, {"Location": "https://elsewhere.example"}), "BrewPage answered HTTP 302"),
        ({"content": "x"}, Reply(201, {"link": "https://evil.example/x"}), "BrewPage returned an answer without a link."),
    ],
)
def test_publish_page_refuses_bad_input_and_answers(calls, args, reply, message):
    calls["reply"] = reply
    with pytest.raises(bp.BrewPageError) as err:
        bp.publish_page(**args)
    assert str(err.value) == message, f"unexpected error for {args}"


def test_tools_upload_file_and_publish_page_emit_text_json_and_variables(calls, monkeypatch):
    monkeypatch.setattr(File, "blob", property(lambda self: b"%PDF-1.7 demo"))
    source = File(url="https://dify.example/files/1", mime_type="application/pdf", filename="report.pdf", type=FileType.DOCUMENT)
    uploaded = list(UploadFileTool.from_credentials({"owner_token": ""})._invoke({"file": source, "visibility": "public"}))
    published = list(PublishPageTool.from_credentials({})._invoke({"content": "<h1>Hi</h1>"}))
    upload_request = calls["requests"][0]
    text = (
        "Published on BrewPage: https://brewpage.app/public/Xk3pQ9mT2a\n"
        "Manage link (private, give it only to the owner): https://brewpage.app/manage#k=bpm_example\n"
        "Expires: 2026-12-15T10:00:00Z\nNotices: TTL clamped to 30 days."
    )
    expected = [("text", text), ("json", OUT)] + [("variable", (k, v)) for k, v in OUT.items()]

    readers = {
        "text": lambda m: ("text", m.message.text),
        "json": lambda m: ("json", m.message.json_object),
        "variable": lambda m: ("variable", (m.message.variable_name, m.message.variable_value)),
    }

    def shape(messages):
        return [readers[m.type.value](m) for m in messages]

    assert (shape(uploaded), shape(published), upload_request["url"], upload_request["params"], upload_request["files"], "X-Owner-Token" in upload_request["headers"]) == (
        expected,
        expected,
        "https://brewpage.app/api/files",
        {"ns": "public"},
        {"file": ("report.pdf", b"%PDF-1.7 demo", "application/pdf")},
        False,
    ), "both tools must emit summary text, JSON and every output_schema variable"
