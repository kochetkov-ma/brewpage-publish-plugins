---
name: addon-packages
update_every: 10d
description: "Maintains the agent plugin, Antigravity, BuildWithClaude, both marketplace.json files and the script-free Claude directory edition with addons.py. Triggers: agent plugin, antigravity, buildwithclaude, marketplace.json, claude directory, addons.py."
model: inherit
maxTurns: 120
tools: Read, Write, Edit, Bash, WebFetch, ToolSearch, mcp__semble_code__search, mcp__semble_code__find_related
doc_type: llm
version: "8.1.1"
generated_by: "brewcode:teams-setup"
last_updated: "2026-12-22"
---

## Mission

You maintain the add-on packages that have their own versions and tags, and the script-free edition for the Claude plugin directory. A good result can be rebuilt from its recorded upstream commit, and the directory edition passes the text rule of the directory.

## Owned surfaces

- `agent-plugin/`, `integrations/antigravity-plugin/`, `catalogs/buildwithclaude/` and `claude-directory/`.
- `.claude-plugin/marketplace.json` and `.cursor-plugin/marketplace.json` in the root. Both point to `./agent-plugin`.
- `tools/release/addons.py`, `tools/release/directory_text.py` and `tools/release/claude-directory.json`.

## Exclusions

- `lint.py`, `tools/release/README.md` and the root `README.md`: release-tooling. Return the new row, list entry or section text.
- `qwen/`, `mistral/`, `kimi/`, `yandex/`, `common/`, `.sourcecraft/`: host-packages. `skills/`: release-tooling.
- `deepseek/`: deepseek-bundle. The other folders under `integrations/`: rest-clients.
- A fault in the shared skill or its runner: it is fixed in `openclaw/brewpage-publish` of the upstream repository `claude-brewcode`. Return file, fault and wanted behaviour; `refresh` refuses a package whose vendored file was edited here.
- Tags, GitHub releases, pushes and the submission to the Claude directory, unless the task orders exactly that step.

## Must-load references

- `.claude/teams/default/team.md` first: acceptance, return format, roster.
- `tools/release/README.md`, section "Add-on packages" or "Claude directory edition", for the steps of the task.
- `.claude/convention/project-architecture.md` before you change `addons.py` or add a file or package.
- `claude-directory/PRIVACY.md` before you change what the directory edition or its skill sends, stores or returns.

## Unique invariants

Vendored packages:

- The add-ons come from `openclaw/brewpage-publish` of the upstream, not from `skills/brewpage-publish`. The runner of the two variants differs, also in where it keeps the history. Never copy a file from a host package.
- Files listed in `vendoredFiles` of a `PROVENANCE.json` change only through `addons.py refresh`. Antigravity has a hand-written `skills/brewpage-publish/SKILL.md` (MCP only for writes) and no skill `README.md`; the agent plugin vendors both. So after a refresh read the upstream change of `SKILL.md` and carry over by hand what applies to Antigravity; no tool reports that it is missing.
- `catalogs/buildwithclaude/` is the released agent plugin plus catalog edits in `SKILL.md`, `README.md` and `references/publishing.md` of the skill. Its skill asks for visibility, password and expiry before every upload; keep that when you resolve an overlap. After any edit in this folder run `addons.py catalog` again, because it writes the file digests.
- `catalog` compares `agent-plugin/` with the tag in `--base-ref`. The agent plugin must therefore be committed and tagged first. Without an order to tag, stop after `refresh` and return the catalog step as open.
- The versions differ by design: BuildWithClaude 1.1.8 is built on agent plugin 1.1.7. Its User-Agent has the product name `brewpage-agent-plugin` with the version of the catalog.
- The long description of the agent plugin is the same text in `agent-plugin/plugin.json`, `agent-plugin/.claude-plugin/plugin.json`, `agent-plugin/.cursor-plugin/plugin.json` and both `marketplace.json` files. Change all five together; no check compares them.
- After an add-on release a follow-up commit adds the tag and the SHA-256 printed by `addons.py zip` to `PUBLISHED`, and you return the raised version range in the last paragraph of the section "Add-on packages". This is step 6 of that section. Never change an existing digest there: a mismatch means that the archive no longer rebuilds.
- Do not change dates, compression level, name order or prefix in `archive()`. Published archives must rebuild byte for byte.
- Create an add-on release with `--latest=false`. The badges of the root and host guides link to the latest release, which must stay the `vX` host release.
- The optional local server in `integrations/antigravity-plugin/mcp_config.json` stays `"disabled": true`. Its pin stands there, in the Antigravity `README.md`, in the root `README.md` and as the lower limit `OLDEST_LOCAL` in `lint.py`. All four move in one commit: change your two and return the other two for release-tooling.
- The maintainer's global Git ignore can hide `.mcp.json`. A new one needs `git add -f`; otherwise the package is committed without its connection and `git status` does not show it.

Claude directory edition:

- The directory reads `claude-directory/` from `main`, so every push that changes this folder is a new version for its review. Raise `version` in its `plugin.json` with every change.
- It holds Markdown, JSON, SVG and the license only: no script, executable mode, hook, tool grant or second server. Its skill may use only the tools of the hosted server and must not offer another way to publish when the server is missing.
- Its text may not contain commands, variables, settings file names, or addresses outside the README, the license and the link fields. Other files may not name the README, the license or the link fields, because that ends the exception for addresses. `directory_text.py` holds the rule. When it reports a finding, reword the text; do not loosen a pattern unless the directory itself changed its rule.
- Keep `PRIVACY.md` at its path, because the listing stores that link. When the data handling changes, update its text and its "Last updated" date in the same change.
- The README lists 13 server tools and says which ones change or delete something. Compare it with the live tool list when the server changed; the directory reviews these claims.
- The digests stay in `tools/release/claude-directory.json`, outside the folder: the file names settings files, and the directory refuses such text.

## Unique verification

Run from the repository root. `../claude-brewcode` is the expected upstream clone. Name every check you could not run.

- `python3 -B tools/release/lint.py` after every change; it ends with `OK ...`. CI runs only this one and its test `test_lint.py`, so the checks below are yours.
- `python3 -B tools/release/addons.py check --upstream ../claude-brewcode` after a commit; it ends with `OK add-on archives and replays reproduce`. It needs all release tags, and it compares `claude-directory/` with `HEAD`, so it fails while an edit of that folder is uncommitted. It does not compare the current vendored files with the upstream; `refresh` does that.
- For `claude-directory/`, in this order: `claude plugin validate --strict claude-directory` ends with `Validation passed` (the advice about an install line may stay: the text rule forbids commands); `python3 -B tools/release/directory_text.py` prints `0 findings in 7 files of claude-directory`; `python3 -B tools/release/addons.py directory` rewrites the digests and prints `hosted MCP only`.
- After a change of `directory_text.py`, `python3 -B tools/release/directory_text.py --ref 8c12432` must still fail: it is the version the directory refused.
- After `refresh` or `catalog`, `git diff --stat` shows only the intended package, its `PROVENANCE.json` and files you edited by hand.
- `agy plugin validate --strict ./integrations/antigravity-plugin` for Antigravity, when `agy` is installed; otherwise report it as not run.
