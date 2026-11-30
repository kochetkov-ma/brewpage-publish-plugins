# BrewPage for Dify

Publish HTML or Markdown pages and upload files from a Dify agent, chatflow or
workflow, and get back an HTTPS link. [BrewPage](https://brewpage.app) needs no
signup or API key.

Source repository: https://github.com/kochetkov-ma/brewpage-publish-plugins/tree/main/integrations/dify-plugin
(part of [BrewPage publishing plugins](https://github.com/kochetkov-ma/brewpage-publish-plugins#readme)).

## Tools

| Tool | Sends | Returns |
| --- | --- | --- |
| **Publish HTML or Markdown page** | Content, format (`html` or `markdown`), optional title, visibility, lifetime | Link, private manage link, ID, visibility, expiry, owner token, reused-existing flag, notices |
| **Upload file** | A Dify file, optional file name, visibility, lifetime. An `.html` or `.md` file becomes a web page | Same fields as above |

Each tool returns a short text (link, manage link, expiry, notices), a JSON
object and workflow variables: `link`, `manage_url`, `id`, `visibility`,
`expires_at`, `owner_token`, `reused_existing`, `notices`.

- **Visibility**: `private` (default) is unlisted and not indexed, but anyone
  with the link can open it. `public` is listed in the
  [BrewPage gallery](https://brewpage.app/galleries) and can be indexed by
  search engines.
- **Manage link**: full control of that one publication (edit, extend,
  delete). Give it only to the person who owns the publication.
- Identical content may return the existing publication
  (`reused_existing` is true) with its original expiry.

## Setup

1. Install the plugin from the Dify Marketplace (or upload the `.difypkg`
   under **Plugins > Install plugin > Local package file**).
2. Open **Tools > BrewPage > Authorize**. The only field, **Owner token**, is
   optional: leave it blank and save to publish without an account.
3. Add **Publish HTML or Markdown page** or **Upload file** to an agent,
   chatflow or workflow.

### Credentials

No API key is required. Without an owner token every publication gets its own
manage link and owner token in the tool output. To keep publications together
and allow lifetimes up to 90 days, create a free profile at
[account.brewpage.app](https://account.brewpage.app), mint an owner token there
and paste it in the authorization. The plugin checks a pasted token with
`GET /api/publications?limit=1`; a revoked or expired token is refused.

## Usage example

Agent prompt: "Turn this meeting summary into a styled page and give me the
link." The agent calls **Publish HTML or Markdown page** with `format:
markdown` and answers with the `link` and the private `manage_url`.

Workflow: an LLM node writes an HTML report, the **Publish HTML or Markdown
page** node publishes it, and an Answer node shows `{{link}}`.

## Connection requirements

- Outbound HTTPS to `brewpage.app` only (`POST /api/html`,
  `POST /api/files`, `GET /api/publications`). Redirects are not followed;
  timeouts are 10 s to connect and 60 s to read.
- Requests send `User-Agent: brewpage-dify/0.1.0 (+https://brewpage.app)`.
- Upload file reads the file from your Dify instance first (Dify's
  `FILES_URL` must be reachable from the plugin runtime).

## Limits

BrewPage is temporary hosting, not permanent storage.

- Lifetime: default 15 days; up to 30 days without an account, up to 90 with a
  free profile (its owner token). Without a profile the API clamps a longer
  lifetime to 30 and says so in `notices`. Content is deleted at expiry.
- Size: page 5 MB; file 5 MB (video 20 MB); request 25 MB. Current values:
  [`/api/limits`](https://brewpage.app/api/limits).
- Writes are rate-limited per IP; a `429` answer is returned as an error with
  the wait time.

API reference: [API guide](https://brewpage.app/api),
[OpenAPI](https://brewpage.app/api/openapi.yaml),
[llms.txt](https://brewpage.app/llms.txt).

## Development

Python 3.12, `dify_plugin` 0.11.1, `requests` 2.34.2, `pytest` 9.2.0,
Dify plugin CLI 0.6.16.

```sh
python3.12 -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -q tests
dify plugin package . -o brewpage-0.1.0.difypkg
```

Tests replace the HTTP layer and never reach the network. `.difyignore` keeps
tests and development files out of the package.

## Privacy

See [PRIVACY.md](PRIVACY.md). Support: [info@brewpage.app](mailto:info@brewpage.app).
MIT; see [LICENSE](LICENSE). The license covers this plugin, not the hosted
BrewPage service.
