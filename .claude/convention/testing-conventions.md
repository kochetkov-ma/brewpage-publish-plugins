---
doc_type: llm
version: "8.6.0"
content_version: "8.6.0"
generated_by: "brewcode:convention-setup"
last_updated: "2026-12-22"
code_read: "2026-12-22"
update_every: 7d
---
# Testing conventions

## Bases and helpers

| Need | Copy from | Trap |
|---|---|---|
| Form of every test | `integrations/zapier-app/test/create_json.test.js` | title `GIVEN .. WHEN .. THEN ..` in all 8 Zapier tests; all 14 JS and Python tests compare whole values and give the assert a message |
| Zapier HTTP mock | `integrations/zapier-app/test/helpers.js::intercept` | call `reset` at the start of each table row: a row that must send nothing leaves its interceptor for the next one |
| Zapier error check | `integrations/zapier-app/test/helpers.js::appError` | the SDK puts message, code and status as JSON into `error.message` |
| Zapier download without credentials | `integrations/zapier-app/test/upload_file.test.js::source` | expect User-Agent `Zapier` and no owner token on every source and redirect hop |
| Dify HTTP mock | `integrations/dify-plugin/tests/test_brewpage.py::calls` | it replaces `requests.request` only; a client call through a session would reach the network |
| AnythingLLM host | `integrations/anythingllm-skill/handler.test.cjs::invocation` | the handler checks its own registration, so register the skill object in `host.functions`; a bare call publishes nothing |
| Shell runner without network | `deepseek/verify-isolation.py::verify` | a fake `curl` on PATH must print the `BP_HTTP_STATUS` trailer and a full receipt with `ownerLink`; `qwen/verify-isolation.py` is a hand-kept twin, change both |
| Version bump of a client | `integrations/zapier-app/test/helpers.js::USER_AGENT` | tests hold the User-Agent as a literal, also in `integrations/dify-plugin/tests/test_brewpage.py` and `integrations/anythingllm-skill/handler.test.cjs` |
| AnythingLLM tests | `integrations/anythingllm-skill/handler.test.cjs` | no workflow runs them: `node --test integrations/anythingllm-skill/handler.test.cjs` |
