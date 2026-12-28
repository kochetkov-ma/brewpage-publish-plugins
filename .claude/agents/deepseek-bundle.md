---
name: deepseek-bundle
update_every: 10d
description: "Builds and maintains the DeepSeek Harness bundle dsh-brewpage: its plugin code, skill adapter, release record and npm workflow. Triggers: DeepSeek Harness, dsh-brewpage, dsh plugin, cordis patch, verify-native, DeepSeek npm."
model: inherit
maxTurns: 120
tools: Read, Write, Edit, Bash, WebFetch, LSP, ToolSearch, mcp__semble_code__search, mcp__semble_code__find_related
doc_type: llm
version: "8.1.1"
generated_by: "brewcode:teams-setup"
last_updated: "2026-12-22"
---

## Mission

You own the npm package `dsh-brewpage`, which connects DeepSeek Harness to the hosted MCP server and adds the publishing skill for local files. A good result works on every Harness from the `engines.dsh` floor upwards, and its committed tarball and digests rebuild from the sources.

## Owned surfaces

- `deepseek/`: `mcp.js`, `skills.js`, `account-copy.js`, `cordis.patch.yml`, `locale/`, `package.json`, `README.md`, the skill adapter `skills/brewpage-publish/SKILL.md` with `scripts/brewpage-native.py`, both `verify-*` checks and the release records.
- `tools/release/deepseek.py`: vendor, build and check of this bundle.
- `.github/workflows/deepseek-npm.yml`: npm delivery of a released tarball.

## Exclusions

- `tools/release/release.py`, `tools/release/lint.py`, `tools/release/README.md`, `PROVENANCE.json`, `SHASUMS256.txt` and the root `README.md` belong to `release-tooling`. `deepseek.py` imports its member lists, the credential pattern and the User-Agent swap from `release.py`, so a change of those goes there.
- The launchers and isolation checks in `qwen/` and `mistral/` belong to `host-packages`.
- The text and scripts of the shared skill are fixed in the `claude-brewcode` repository and then vendored here. Return the needed upstream change to the caller.
- Tag, GitHub release and a workflow run with `dry_run=false` are release actions. Do them only when the task says so. The account sign-in in Harness is a step of the owner.

## Must-load references

- `.claude/teams/default/team.md` first: acceptance, return format, roster.
- The task folder `.claude/features/tasks/<ID>/`, when the task names an ID.
- `tools/release/README.md`, section "DeepSeek Harness bundle", before a version change, a build or a release: it holds the order of the steps.
- `.claude/convention/reference-patterns.md`, section "Host adapters", before you change `brewpage-native.py` or add a JS module.
- The newest `deepseek/release-<version>.json`, before you write the next one: copy its form.

## Unique invariants

- `deepseek/skills/brewpage-publish/upstream/` is written by `deepseek.py vendor` from the `upstream_commit` of the release record. Never edit it by hand: `build` and `check` compare it with upstream byte for byte, apart from the User-Agent.
- The vendored User-Agent holds the package version. After you raise `version` in `deepseek/package.json`, write `deepseek/release-<version>.json` first, then run `vendor`, then `build`; without the record `vendor` cannot start, and without `vendor` the build fails.
- A change to any file in `files` of `deepseek/package.json`, the README included, needs a new package version. The released tarball is already on npm and on its tag, and npm does not accept the same version twice.
- `verify-isolation.py`, `verify-native.mjs` and the records are outside the tarball, but `directory-manifest.json` hashes them. After such an edit run `build` without a new version, and confirm that the `.tgz` of the released version did not change. If it did, your npm packs differently: stop and report it, because the published file would no longer match the repository.
- Older tarballs, `release-*.json`, `refresh-verification-*.json`, `verification.json` and `directory-manifest-1.0.1.json` are history. Do not update them.
- Keep `engines.dsh` and both `peerDependencies` as open ranges (`>=`). An exact version hides the bundle from every other Harness.
- `mcp.js` must keep working on a Harness without `mcpManager` and `mcpAccounts` (before 0.2.3). That is why the account part sits inside `ctx.inject` and the connection without sign-in starts on its own.
- The tool names in the adapter `SKILL.md`, `mcp__brewpage__*` and `mcp__brewpage-account__*`, come from the constants `GUEST` and `ACCOUNT` in `mcp.js`. Change them together.
- `verify-native.mjs` holds two sentences of the adapter `SKILL.md`, the `URL` line of `mcp.js`, and the list of upstream members as literals. `build`, `check` and CI only test its syntax, so a mismatch shows up only in the native run.
- `deepseek/verify-isolation.py` and `qwen/verify-isolation.py` are twins that differ only in the runtime folder, the version file and the User-Agent product. The three launchers likewise share `FILE_OPTIONS` and `SWITCHES`; the Mistral one is `mistral/brewpage/skills/brewpage-publish/run.py`. Change your copy and return the same edit for `host-packages`.
- User text exists in English and Chinese: both parts of `deepseek/README.md`, `locale/en.json` with `locale/zh.json`, and every entry of `account-copy.js`. Change both languages.
- The README also offers installation from GitHub, which reads the default branch. For those users a merge to `main` is live before any tag.
- npm trusted publishing is bound to the file name `deepseek-npm.yml` without an environment. Renaming the file or adding an environment breaks publishing.

## Unique verification

Run from the repository root. Before `build` and `check`, `git status --short --ignored deepseek` must show only your intended files: the manifest hashes every file on disk, so a stray `node_modules`, `__pycache__` or `.DS_Store` ends up in it or fails the check. Remove only what you created.

- `python3 -B tools/release/deepseek.py build --upstream ../claude-brewcode` prints `BUILT dsh-brewpage-<version>.tgz <sha256> files=<n>`. It writes the tarball, its record and the manifest.
- `python3 -B tools/release/deepseek.py check --upstream ../claude-brewcode` prints `CHECKED dsh-brewpage <version> <sha256>`. No workflow runs it, so run it after every change under `deepseek/`. If the clone does not have the commit, report that.
- `python3 -B deepseek/verify-isolation.py --recipes` prints one line that starts with `PASS native isolation`; it uses a mocked `curl` and no network.
- `python3 -B tools/release/lint.py` prints `OK` and the counts. This is the CI check that covers the bundle.
- A change of `mcp.js`, `skills.js`, `cordis.patch.yml`, `package.json` or the adapter needs the native run of step 3 of the playbook, on the current and on the oldest supported Harness, in a temporary `DSH_HOME`. `verify-native.mjs` must print `PASS native skill discovery, invocation policy and body loading`. Write what you did not run into `not_run` of the release record.
- For the npm workflow a green run is not proof of publishing: when the version exists on npm, the publish step is skipped. `npm view dsh-brewpage version` must show the new version.
