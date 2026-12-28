---
doc_type: llm
version: "8.1.1"
generated_by: "brewcode:teams-setup"
last_updated: "2026-12-22"
update_every: 7d
---

# rest-clients: details for some tasks

## Raising a version

Raise a version only when the task asks for it. All places of one client change together; the tests hold the User-Agent as a literal and fail otherwise.

| Client | Source of the version | Also change |
|---|---|---|
| Zapier | `integrations/zapier-app/package.json` | `package-lock.json` (two places at its top), `test/helpers.js::USER_AGENT`, the User-Agent line in `README.md` |
| Dify | `integrations/dify-plugin/brewpage_client.py::VERSION` | top-level `version` in `manifest.yaml`, `UA` in `tests/test_brewpage.py`, the User-Agent line and the `.difypkg` name in `README.md` |
| AnythingLLM | `integrations/anythingllm-skill/plugin.json` | the User-Agent in `handler.js` and in `handler.test.cjs` |
| n8n template | the User-Agent `brewpage-n8n/1.0` in the node "Publish report" | nothing else |

Then search the folder of the client for the old version. `schema: skill-1.0.0` in the AnythingLLM `plugin.json` and `meta.version` in the Dify manifest are format versions and stay.

## n8n template

- The file must be safe to import and run at once. It ships with `dryRun: true`, `visibility: 'CHOOSE'`, `acknowledgeWriteOnce: false`, `active: false`, empty `pinData`, and no saved executions, because an execution log would hold the owner token of the API answer.
- The lifetime is exactly one day and the owner token is not kept, so nobody can delete a report early. Do not make the lifetime longer without keeping the token.
- The nodes "Validate sources" and "Validate access and prepare" repeat the checks of `dryRun`, title, lifetime, visibility and acknowledgement. Change both.
- "Reader URL only" is the only output meant for sharing. It accepts two link forms, `https://brewpage.app/public/<id>` and `https://<name>.brewpage.app/`; a new link form of the API must be added there.
- Text from GitHub goes through `escape` in "Build release digest" before it enters the HTML.
- Both HTTP nodes refuse redirects.
- The sticky notes and `README.md` repeat the steps and limits, the node count (17) and the n8n version of the last real test (2.44.7). Change the version only after a real import and execution.

## Submissions and hosted versions

- Zapier: section "Publication" of `integrations/zapier-app/README.md` has the owner's steps, the listing texts and the review rules. `.zapierapprc` already maps the registered app 249557; a second `register` would create a duplicate.
- AnythingLLM: a reimport over an installed skill can report success and keep the old handler. The README describes the safe replacement; do not shorten it.
- A listing counts as live only with a public page of that platform. Local validation and green CI do not prove it.
