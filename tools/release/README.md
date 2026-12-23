# Release tooling for the AI-agent packages

Rebuilds everything a release of the five host packages (`qwen/`, `mistral/`,
`kimi/`, `yandex/`, `common/`) derives from the hand-written files:
the vendored publishing skill, the archives, the manifests and receipts,
`PROVENANCE.json` and `SHASUMS256.txt`. The add-on packages `agent-plugin/`,
`integrations/antigravity-plugin/` and `catalogs/buildwithclaude/` have their own
tags and use `addons.py` ([Add-on packages](#add-on-packages)). `claude-directory/`
is written by hand; `addons.py` keeps only its digests
([Claude directory edition](#claude-directory-edition)).

Release 1.0.5 is the reference: `check.sh` rebuilds it from tag `v1.0.4` plus
upstream commit `48255159` and gets the committed tree and the published
release assets byte for byte.

## Files

| File | Purpose |
| --- | --- |
| `releases/<version>.json` | Inputs of one release |
| `release.py` | `vendor`, `build`, `outputs`, `assets` (and `reset`, used by `check.sh`) |
| `generate.sh` | `vendor`, `build`; writes into the checkout |
| `check.sh` | Rebuilds a committed release in a temp dir and compares; the checkout is only read |
| `addons.py` | Add-on packages: `refresh`, `catalog`, `directory`, `zip`, `check` |
| `lint.py` | CI check of all host folders: hosted MCP by default, no old pins, archives match their sources |
| `test_lint.py` | Test of `lint.py`, run by CI: old pins in the code-host skill copies fail |

## Inputs

One release file per release, `releases/<distribution version>.json`:

| Field | Meaning |
| --- | --- |
| `distribution_version` | Version of the collection, the release tag without `v` |
| `baseline` | Tag of the previous release; old manifests, archives and versions are read from it |
| `upstream_commit` | Full commit hash in `kochetkov-ma/claude-brewcode`; source of `skills/brewpage-publish` |
| `upstream_label` | Upstream version as written in receipts, e.g. `claude-brewcode v6.12.11` |
| `skill_layout` | `reconcile` (upstream v7.0.0 and later) packages the five canonical `references/` files plus the entry, guide, license and four helpers; `recipes` is the same without `reconcile.md`; `legacy` (the default for historical releases) packages the original seven files |
| `versions` | New version of each host package; every one must differ from the baseline |
| `catalog_versions` | Optional since 1.0.8: User-Agent version of the code-host catalog copies `gitverse` (`skills/brewpage-publish/`) and `sourcecraft` (`.sourcecraft/skills/brewpage-publish/upstream/`); when present, both folders are vendored, checked and listed in `PROVENANCE.json` |
| `tools` | Exact Python, zlib, Node and npm versions; the scripts refuse to run with others |
| `notes` | Release wording that goes into the receipts and manifests |

Release files up to 1.1.6 also list `deepseek`; `check.sh` still rebuilds them with it.
Everything the receipts call `pass` is run by `build`.

Archive bytes depend on the toolchain (zlib output, `zipfile` headers, npm
tarball layout), so `tools` pins it. 1.0.5 was built with Python 3.14.10,
zlib 1.2.12, Node 24.15.0 and npm 11.12.1.

The scripts read the release's skill members from raw GitHub at
`upstream_commit`. `--upstream <clone>` checks the exact local Git tree and
compares the member bytes against it. A `recipes` or `reconcile` release needs it.

## Release sequence

Run from the repository root, on a clean checkout of `main`. `X` is the new
distribution version.

1. Write `tools/release/releases/X.json` (copy the previous one).
2. Edit by hand what the release changes: package versions in
   `qwen/plugin.json`, `mistral/brewpage/plugin.json` and
   `kimi/brewpage-publish/kimi.plugin.json`, the host `SKILL.md` adapters,
   `verify-isolation.py`, the package READMEs and the root `README.md`.
3. Generate:

   ```bash
   bash tools/release/generate.sh tools/release/releases/X.json --upstream ../claude-brewcode
   ```

   A second run over its own result changes nothing.

4. Review `git status` and `git diff`, commit, then prove the commit rebuilds:

   ```bash
   bash tools/release/check.sh tools/release/releases/X.json --ref HEAD --upstream ../claude-brewcode
   ```

5. Push, then write the release assets into a new directory:

   ```bash
   python3 tools/release/release.py assets --ref HEAD --out /tmp/brewpage-plugins-X
   ```

## Generated files: never edit by hand

`python3 tools/release/release.py outputs --config tools/release/releases/X.json`
prints the exact list. In short:

- the configured skill members in each of the six package folders, plus the two
  code-host catalog folders when `catalog_versions` is set (upstream bytes;
  host packages differ only in the User-Agent value). The SourceCraft
  `SKILL.md` above its `upstream/` is hand-written; `build` checks its
  frontmatter, that every `{{ input }}` is declared, and its User-Agent
- the new archive of every package and `common/brewpage-publish.zip`
- `common/manifest.json`, `qwen/manifest.json`, `mistral/manifest.json`,
  `yandex/manifest.json` and the kept copies `qwen/manifest-<previous>.json`,
  `mistral/manifest-<previous>.json`, `mistral/validation-<previous>.json`
- `qwen/refresh-verification-<v>.json`, `kimi/refresh-verification-<v>.json`,
  `mistral/validation.json`
- `kimi/directory-manifest.json`, `kimi/source-hashes.json`
- `PROVENANCE.json`, `SHASUMS256.txt`
- release only, not committed: `brewpage-publish-plugins-<X>.zip`, the source
  snapshot of the release commit, written by `assets`

Archive conventions: deflate, byte-sorted entry names, entry date 2026-01-01,
executable bit from the file mode. Qwen and Mistral Vibe retain their
baseline host files and take the vendored skill members from the selected layout.

## Verify

```bash
bash tools/release/check.sh tools/release/releases/1.0.5.json --ref v1.0.5
```

exports the ref twice into a temp dir, removes the generated files from one
copy, resets its vendored files to the baseline, regenerates and runs
`diff -r` on the two trees; then it writes the release assets from the ref and
runs `shasum -a 256 -c SHASUMS256.txt` on them. Any difference fails.

To compare with a published release as well (only with the release tag as
`--ref`: the source snapshot holds every file of the ref, so a later commit
gives a different snapshot):

```bash
gh release download v1.0.5 --repo kochetkov-ma/brewpage-publish-plugins --dir /tmp/published-1.0.5
bash tools/release/check.sh tools/release/releases/1.0.5.json --ref v1.0.5 --assets /tmp/published-1.0.5
```

`build` itself runs the checks the receipts cite: source bytes against raw
GitHub, `bash -n`, `node --check`, Python compile, the credential pattern
scan, archive CRC and roundtrip, `qwen/verify-isolation.py` and
`mistral/brewpage/skills/brewpage-publish/run.py --check-isolation`.

## Steps that stay by hand

- GitHub release: tag `vX` on the release commit, title
  `BrewPage publishing plugins X`, people-facing notes, and every file of the
  `assets` directory uploaded (`gh release create vX <dir>/*`).
- Native catalogs take the new archive by manual re-import: Yandex AI Studio
  (`yandex-brewpage-publish-v<v>.zip`, Agent Core > Skills) and Mistral Work
  (`mistral-work-brewpage-publish-v<v>.zip`).
- The ClawHub listing of the original skill is published from
  `kochetkov-ma/claude-brewcode`, not from this repository.

## Add-on packages

`agent-plugin/` vendors every file of claude-brewcode `openclaw/brewpage-publish`
with its own User-Agent. `integrations/antigravity-plugin/` does the same except for
two files: its `skills/brewpage-publish/SKILL.md` is written by hand (writes go
through MCP only) and it has no skill `README.md`. `catalogs/buildwithclaude/` is
`agent-plugin/` plus its own skill edits. Each `PROVENANCE.json` records the upstream
commit, the member manifest (SHA-256 of `mode<TAB>sha256<TAB>name` lines) and the
digest of every vendored file, in the catalog of every package file. Run from a clean `main`;
`V` is the agent-plugin version, `C` the catalog version, `SHA` the full
upstream commit.

1. Edit the version carriers by hand: `version` in `agent-plugin/plugin.json`,
   `agent-plugin/.claude-plugin/plugin.json`, `agent-plugin/.cursor-plugin/plugin.json`
   and `integrations/antigravity-plugin/plugin.json`, and the versions in both READMEs.
2. `python3 tools/release/addons.py refresh --upstream ../claude-brewcode --commit SHA --version V`
   (`--only integrations/antigravity-plugin` moves Antigravity alone)
   rewrites the vendored files and both `PROVENANCE.json`. It refuses when a
   vendored file differs from its recorded upstream or an upstream member was
   removed; a member added upstream is vendored as a new file. For Antigravity it
   neither writes nor reports `SKILL.md` and the skill `README.md`: read the upstream
   change of `SKILL.md` and carry over by hand what applies there.
3. Commit, push and tag `brewpage-agent-plugin-vV` (lightweight, like the host tags).
4. Edit `version` in `catalogs/buildwithclaude/.claude-plugin/plugin.json` and its
   README, then `python3 tools/release/addons.py catalog --base-ref brewpage-agent-plugin-vV --version C`.
   It three-way merges the catalog skill edits onto that tag, keeps a new upstream
   insertion next to an unchanged catalog line, copies a skill file new in that
   tag with the catalog User-Agent, and stops on any other overlap; then edit the
   overlapping catalog line to the new base wording, rerun, restore the catalog
   wording by hand and rerun once more to refresh the digests.
   Commit, push and tag `brewpage-buildwithclaude-plugin-vC`.
5. `python3 tools/release/addons.py zip --ref <tag> --package agent-plugin|buildwithclaude --out DIR`
   writes the release archive; upload it with `gh release create <tag>`.
   Antigravity installs from the checkout and has no archive.
6. After the releases, in a follow-up commit, add each tag with the SHA-256 printed by
   `addons.py zip` to `PUBLISHED` in `addons.py`, and raise the version ranges in the
   last paragraph of this section. Never change an existing digest. Proof:
   `python3 tools/release/addons.py check --upstream ../claude-brewcode`

`python3 tools/release/addons.py check --upstream ../claude-brewcode` rebuilds the
published archives of agent-plugin 1.1.1 to 1.1.8 and BuildWithClaude 1.1.2 to
1.1.9 and compares their SHA-256. It then replays the 1.1.2 refresh and the 1.1.3
catalog rebase from their parent commits. Every package file must come out byte
for byte, with the same mode.

## DeepSeek Harness bundle

Since 1.2.0 `deepseek/` is released alone on the tag `dsh-brewpage@X`, the form the
Harness index generator reads for one package of a repository. `PROVENANCE.json` and
`SHASUMS256.txt` describe the `vX` releases, which no longer include it.

1. Edit `version` in `deepseek/package.json` and write `deepseek/release-X.json`
   (`version`, `upstream_commit`, `change`, `verification`). Keep `engines.dsh` open
   upwards: an exact version hides the bundle from every other Harness.
2. `python3 tools/release/deepseek.py vendor --upstream ../claude-brewcode`, then the same with
   `build`. `build` runs the isolation check, packs the tarball and fills in its digest.
3. In a temporary `DSH_HOME`, install the tarball on the current Harness and on the oldest
   supported one. Publish, read and delete a test page. For the skill, copy
   `verify-native.mjs` beside a `node_modules` with the Harness and the tarball, and run it.
4. Record the results in `release-X.json`, repeat `build`, commit, then run `check`.
5. After the merge, tag the commit `dsh-brewpage@X` and attach the tarball and
   `release-X.json` to its GitHub release. Do not mark it as the latest release.
6. Run the `DeepSeek npm` workflow with `version=X`, first with `dry_run=true`. It publishes the
   release tarball through npm trusted publishing; the first version needs the owner.

## Claude directory edition

`claude-directory/` is the script-free plugin for the Claude plugin directory: one
Markdown skill, the hosted MCP server and its own privacy policy. It vendors
nothing and has no archive or tag: the directory reads the folder from `main`, so a
push there is a new version for its review. After an edit:

1. Raise `version` in `claude-directory/.claude-plugin/plugin.json`. If the plugin or
   the server handles data in another way, update `claude-directory/PRIVACY.md`, the
   only copy of the policy. Keep its path: the directory listing stores that link.
2. `claude plugin validate --strict claude-directory`
3. `python3 tools/release/directory_text.py` finds text the directory refuses: commands,
   variables, settings file names and web or email addresses. Addresses may stay in the
   README, the license and the link fields of the manifest and the server file, and only
   while no other text names those files or fields. `--ref` reads a commit; `8c12432`, the
   refused 1.0.1, must fail.
4. `python3 tools/release/addons.py directory` runs that check, then rewrites the version
   and file digests in `tools/release/claude-directory.json`, kept outside the folder
   because it names settings files. It refuses scripts, executable modes, tool grants,
   hooks and any server other than `https://brewpage.app/mcp`. `addons.py check` repeats
   the test.

## Limits

All five host packages move to a new version in one release and take the same
upstream commit. A release that changes host-owned archive members needs an
explicit update to the member selection in `release.py`.
