---
doc_type: llm
version: "8.6.0"
content_version: "8.6.0"
generated_by: "brewcode:convention-setup"
last_updated: "2026-12-22"
code_read: "2026-12-22"
update_every: 7d
---
# Reference patterns

## REST clients under integrations

| Work | Copy from | Keep / trap |
|---|---|---|
| New Zapier action or API route | `integrations/zapier-app/creates/publish_page.js::perform` | add the exact method and path to `integrations/zapier-app/lib/brewpage.js::API_PATHS`; an unlisted route silently goes out without User-Agent, owner token, redirect refusal and mapped errors |
| Zapier step that downloads a source file | `integrations/zapier-app/creates/upload_file.js::perform` | `raw: true` keeps the owner token off the download, also when the source is on brewpage.app |
| API call in any client | `integrations/dify-plugin/brewpage_client.py::_send` | API calls refuse redirects in the Zapier, Dify and AnythingLLM clients, so an owner token or a write never follows one |
| Link taken from an API answer | `integrations/dify-plugin/brewpage_client.py::result` | the Zapier, Dify and AnythingLLM clients return it only if it is https on brewpage.app or a subdomain; a 2xx without such a link is no success |
| New Dify tool | `integrations/dify-plugin/tools/publish_page.py::PublishPageTool` | also a YAML beside it and a line in `integrations/dify-plugin/provider/brewpage.yaml`, which CI does not check; both file names go into the package member list of `.github/workflows/dify-plugin.yml`, else CI fails |
| New Dify output field | `integrations/dify-plugin/brewpage_client.py::result` | every key is emitted as a workflow variable: declare it in `output_schema` of both `integrations/dify-plugin/tools/publish_page.yaml` and `integrations/dify-plugin/tools/upload_file.yaml` |
| Chat text of a Dify tool | `integrations/dify-plugin/brewpage_client.py::summary` | carries the manage link, never the owner token; the token goes only to JSON and variables |

## Host adapters

| Work | Copy from | Keep / trap |
|---|---|---|
| Upstream runner got a new option | `qwen/skills/brewpage-publish/scripts/brewpage-native.py::translate_paths` | add it by hand to `FILE_OPTIONS` or `SWITCHES` in 3 launchers: this one, `deepseek/skills/brewpage-publish/scripts/brewpage-native.py`, `mistral/brewpage/skills/brewpage-publish/run.py`; an unlisted switch shifts the pairs and later paths skip the `.claude` check |
| New root JS module of the DeepSeek bundle | `deepseek/mcp.js::apply` | list it in `files` of `deepseek/package.json` and in the syntax list of `tools/release/deepseek.py::verify_sources` |

## Do not copy

| Seen in | Why | Instead |
|---|---|---|
| `integrations/anythingllm-skill/handler.js::runtime` | a wrong lifetime, format or visibility silently becomes the default | raise a plain error before the request, as `integrations/dify-plugin/brewpage_client.py::_params` does |
