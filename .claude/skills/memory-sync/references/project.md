---
claude_line: "CLAUDE.md"
doc_type: llm
generated_by: "brewdoc:memory-sync-setup"
last_updated: "2026-12-22"
files_cksum: "writer.md:2068134966 checker.md:3712371119 docs-guide.md:2333789094 memory-guide.md:140935594 agent-audit.md:2171476681 prompting-guide.md:1497128404 hard-sync.md:1296415813 verify.sh:2827807113 SKILL.md:2379782963"
---
# What /memory-sync knows about this project

Documentation: context only
Language: English; other languages only as trigger words in descriptions
Emphasis: none

## Files

The first row that matches a file counts; a file without a row is edited by `general-purpose`.

| Files | Treatment | Owner | Why |
|---|---|---|---|
| `**/upstream/**` | out | - | vendored from claude-brewcode by the release scripts |
| `skills/brewpage-publish/**` | out | - | generated GitVerse copy of the upstream skill |
| `common/brewpage-publish/**` | out | - | upstream skill, byte for byte |
| `kimi/brewpage-publish/skills/**` | out | - | vendored upstream skill |
| `agent-plugin/skills/**` | out | - | vendored by `tools/release/addons.py refresh` |
| `integrations/antigravity-plugin/skills/brewpage-publish/references/**` | out | - | vendored by `tools/release/addons.py refresh` |
| `catalogs/buildwithclaude/skills/**` | out | - | merged by `tools/release/addons.py catalog` |
| `claude-directory/**` | out | - | every push there is a new version for the directory's review |
| `AGENTS.md` | edit | release-tooling | it owns the root guidance |
| `.claude/teams/default/refs/**` | edit | - | detail files of the team agents |

## Facts

| Claim | How to verify |
|---|---|
| version of the host packages | `jq -r .version qwen/plugin.json mistral/brewpage/plugin.json kimi/brewpage-publish/kimi.plugin.json` |
| version and Harness range of the DeepSeek bundle | `jq -r '.version, .engines.dsh' deepseek/package.json` |
| versions of agent plugin, Antigravity, BuildWithClaude and directory edition | `jq -r .version agent-plugin/plugin.json integrations/antigravity-plugin/plugin.json catalogs/buildwithclaude/.claude-plugin/plugin.json claude-directory/.claude-plugin/plugin.json` |
| tool versions that make release archives reproducible | `jq -r .tools "$(ls tools/release/releases/*.json \| sort -V \| tail -1)"` |
| upstream folder of the host packages and of the add-ons | `rg -n '^UPSTREAM_DIRECTORY\|^SOURCE =' tools/release/release.py tools/release/addons.py` |
| what the CI lint covers | `rg -n -A3 '^(MANIFESTS\|CONNECTIONS\|GUIDES\|SHIPPED\|OLDEST_LOCAL)' tools/release/lint.py` |
| pin of the optional local MCP server | `rg -o 'brewpage-mcp@[0-9.]+' README.md integrations/antigravity-plugin` |
| published add-on archives | `rg -o 'plugin-v[0-9.]+' tools/release/addons.py` |
| the CI of the host packages runs only the lint and its test | `rg -n 'run:' .github/workflows/host-packages.yml` |
| number of mirrors | `rg -n 'url: git@' .github/workflows/mirrors.yml` |
| the npm workflow of the DeepSeek bundle starts as a dry run | `rg -n -A4 'dry_run:' .github/workflows/deepseek-npm.yml` |
| Zapier scripts | `jq -r .scripts integrations/zapier-app/package.json` |
| Node and npm of the Zapier CI | `rg -n 'node-version\|npm --version' .github/workflows/zapier-app.yml` |
| Python and Dify CLI of the Dify CI | `rg -n 'python-version\|DIFY_CLI_VERSION:' .github/workflows/dify-plugin.yml` |
| allowed Zapier API routes | `rg -n -A3 'API_PATHS = ' integrations/zapier-app/lib/brewpage.js` |
| versions of the Dify and AnythingLLM clients | `rg -n '^VERSION\|^version\|"version"\|brewpage-skill/' integrations/dify-plugin/brewpage_client.py integrations/dify-plugin/manifest.yaml integrations/anythingllm-skill/plugin.json integrations/anythingllm-skill/handler.js` |
| launchers with hand-kept option lists | `rg -c 'FILE_OPTIONS' qwen/skills/brewpage-publish/scripts/brewpage-native.py deepseek/skills/brewpage-publish/scripts/brewpage-native.py mistral/brewpage/skills/brewpage-publish/run.py` |
| owned paths of the team agents | `rg -n '^\|' .claude/teams/default/team.md` |

## House rules

| What | Rule |
|---|---|
| public repository | no absolute home path, e-mail address, private project or server name in any instruction file |
| new agent | must pass `claude plugin validate .claude/agents` and get a row in `.claude/teams/default/team.md`; no two agents own the same path |
| convention rows | point to `path::symbol` that exists |
| `.claude/` and `.mcp.json` | a global ignore file of a maintainer may hide them: check a new file with `git check-ignore -v` |
