---
last_updated: "2026-12-22"
update_every: 7d
---

# release-tooling: details for some tasks

## New release file `tools/release/releases/X.json`

Copy the file of the previous release and change:

- `distribution_version`, and `baseline` to the tag of the previous `v` release. Old manifests, archives and versions are read from that tag, so it must exist locally.
- `upstream_commit` (full 40 characters) and `upstream_label`. host-packages needs both for the guides of `common/` and `yandex/`.
- `versions` and `catalog_versions`. Every host package must get a version that differs from the baseline, also when only one of them changed; otherwise `build` stops with `every package must move to a new version`. Do not list `deepseek`: it has its own release.
- `tools`: the installed Python, zlib, Node and npm. npm is compared although the current releases do not pack with it.
- `notes`: they are copied into receipts and manifests that users can read.
  - `change` says what this release changes for a user.
  - `isolation_asserts` may name only what `qwen/verify-isolation.py` really asserts.
  - `yandex_native_import` names the version of the archive. It stays "pending" until somebody has imported that archive.

Versions that `build` compares with the release file: `qwen/plugin.json`, `mistral/brewpage/plugin.json`, `kimi/brewpage-publish/kimi.plugin.json`, and the User-Agent in `.sourcecraft/skills/brewpage-publish/SKILL.md`. Yandex, Mistral Work and the GitVerse copy have no version file: their version stands only in the release file and in the generated User-Agent.

## Upstream skill member added or removed

`upstream()` compares the pinned Git tree with the member list and stops with `upstream skill file set changed`. Then:

1. Add a new layout to `SKILL_LAYOUTS` in `release.py` and leave the existing ones as they are: `legacy` belongs to releases up to 1.0.8, `recipes` to 1.1.0 through 1.2.2, `reconcile` to 1.2.3. A changed old layout breaks the replay of those releases.
2. Add the number of members to `COUNT_WORDS`. Follow every use of `REFERENCE_MEMBERS`: `vendor` and `reset` accept a missing file only for these names, and `assets` derives the layout from them.
3. `deepseek.py` builds its `MEMBERS` from `CORE_MEMBERS` and `REFERENCE_MEMBERS`. Agree the change with deepseek-bundle, because its committed bundle must still pass its check.
4. Tell host-packages: the file counts in the guides are written as words ("twelve", "thirteen", "fourteen", "eighteen-file"). The root `README.md` says "twelve canonical files".

Commit 58addcf shows the whole change for `reconcile.md`.

## New hand-written file in a host package

The Qwen and Mistral Vibe archives take their host-owned members from the baseline manifest. A new file there needs a change of the member selection in `release.py`: Mistral Vibe stops with `file set changed`; Qwen stops only for files under `skills/` and leaves any other new file out of the archive silently. Kimi, Yandex and `common/mistral-work/` pack the whole folder, so a new file outside the vendored skill is included without a change. In a vendored skill folder, `common/brewpage-publish/` included, and in `.sourcecraft/`, any extra file stops `build`.

## Checks after a change of `release.py`

Replay one release per layout, each with the tools its release file pins:

- `bash tools/release/check.sh tools/release/releases/1.0.5.json --ref v1.0.5` for `legacy`. It also packs the DeepSeek tarball with npm.
- `bash tools/release/check.sh tools/release/releases/1.2.2.json --ref v1.2.2 --upstream ../claude-brewcode` for `recipes`.
- `bash tools/release/check.sh tools/release/releases/1.2.3.json --ref v1.2.3 --upstream ../claude-brewcode` for `reconcile`.

`check.sh` runs the scripts of the checkout against the tree of the tag, so it proves the changed `release.py`. It reads the skill members from raw GitHub and needs network.
