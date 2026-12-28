---
doc_type: llm
version: "8.6.0"
content_version: "8.6.0"
generated_by: "brewcode:convention-setup"
last_updated: "2026-12-22"
code_read: "2026-12-22"
update_every: 7d
---
# Project architecture

## Where things live

| Surface | Path | Note |
|---|---|---|
| Hand-written REST clients | `integrations/zapier-app/`, `integrations/dify-plugin/`, `integrations/anythingllm-skill/`, `integrations/n8n-templates/` | no vendored skill and no release tooling; `integrations/antigravity-plugin/` beside them is vendored by `tools/release/addons.py` |
| Skill copies at the root | `skills/brewpage-publish/` | generated for code-host catalogs, not the source of the other copies |
| Two upstream variants of the skill | `tools/release/release.py::UPSTREAM_DIRECTORY`, `tools/release/addons.py::SOURCE` | host packages come from `skills/`, add-ons from `openclaw/` of the upstream; the add-on runner keeps history in the workspace root, not in `.claude/`: never sync one from the other |
| Public mirrors | `.github/workflows/mirrors.yml` | every push to main and every tag goes to 3 other code hosts |

## Build, generated code, migrations

| What | Path | Trap |
|---|---|---|
| New package, manifest or MCP connection | `tools/release/lint.py::MANIFESTS` | CI checks only what is listed in `MANIFESTS`, `CONNECTIONS`, `GUIDES` and `SHIPPED`; an unlisted package passes unchecked |
| Pinned local MCP server | `tools/release/lint.py::OLDEST_LOCAL` | raise it together with the pins, else CI accepts the old ones |
| After an add-on release | `tools/release/addons.py::PUBLISHED` | add the tag and archive SHA-256 in a follow-up commit: step 6 of "Add-on packages" in `tools/release/README.md` |
| CI coverage of releases | `.github/workflows/host-packages.yml` | runs only `tools/release/lint.py` and its test `tools/release/test_lint.py`; `tools/release/check.sh`, the `check` of `tools/release/addons.py` and `tools/release/deepseek.py`, and `tools/release/directory_text.py` run by hand |
| DeepSeek digests | `tools/release/deepseek.py::directory_manifest` | hashes every file under `deepseek/`, untracked ones too: remove `node_modules` and `__pycache__` before build and check |
| Version of a REST client | `integrations/dify-plugin/brewpage_client.py::VERSION` | also in `integrations/dify-plugin/manifest.yaml`; AnythingLLM has it in `integrations/anythingllm-skill/plugin.json` and `integrations/anythingllm-skill/handler.js`; Zapier reads `integrations/zapier-app/package.json` |

## Naming

| Kind | Example | Rule |
|---|---|---|
| User-Agent | `tools/release/release.py::user_agent` | `brewpage-<client>/<package version> (+https://brewpage.app)`, one product name per distribution |

## Deliberate deviations

| Path | Why it stays |
|---|---|
| `common/brewpage-publish/scripts/brewpage-lib.sh::BP_UA` | the original skill keeps upstream bytes, so its User-Agent says `ClaudeCode` |
| `catalogs/buildwithclaude/skills/brewpage-publish/scripts/brewpage-lib.sh::BP_UA` | product name of the agent plugin with the catalog's own version; `tools/release/addons.py::catalog` writes it |
| `tools/release/addons.py::archive` | other entry dates and compression level than `tools/release/release.py::zip_bytes`: published archives must rebuild byte for byte, do not merge the two |
| `integrations/anythingllm-skill/handler.js::ownerReceipt` | returns the owner token in the reply: the host sends it straight to a saved private chat, past the model |
| `integrations/anythingllm-skill/handler.js::publish` | lifetime stops at 30 days: the skill takes no owner token, and 90 needs a profile |
| `integrations/zapier-app/creates/create_json.js::perform` | no visibility field: JSON documents are always private |
| `integrations/anythingllm-skill/handler.js::publish` | User-Agent is `anythingllm-brewpage-skill/<version>`, the one hand-written client outside the `brewpage-<client>` form |
