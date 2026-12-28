---
last_updated: "2026-12-22"
update_every: 7d
---

# host-packages: details for some tasks

## Raise versions for a host release

You edit the hand-written places first; then release-tooling runs `generate.sh`. All five host packages and both code-host copies move to a new version together. Take version, upstream commit and upstream label from `tools/release/releases/X.json`.

Checked by `build`, which stops when one is wrong:

- `version` in `qwen/plugin.json`, `mistral/brewpage/plugin.json` and `kimi/brewpage-publish/kimi.plugin.json`.
- The User-Agent `brewpage-sourcecraft/X (+https://brewpage.app)` in `.sourcecraft/skills/brewpage-publish/SKILL.md`. Step 2 of the release playbook does not name this place.

Checked by nobody:

- `qwen/README.md`, `kimi/README.md`, `mistral/brewpage/README.md`: download link, archive name and the sentence under "Compatibility".
- `mistral/README.md`: archive name and the sentence about `validation.json`.
- `yandex/README.md` and `common/README.md`: archive names, User-Agent, and the upstream version with the full commit hash as text and in the link.

Find what is left with this command. A hit may stay only where the sentence speaks about that old version:

```bash
rg -n -F "<old version>" qwen/README.md kimi/README.md mistral/README.md mistral/brewpage/README.md yandex/README.md common/README.md .sourcecraft/skills/brewpage-publish/SKILL.md
```

`qwen/README.md` and `mistral/brewpage/README.md` are inside the archives, so a later correction changes the archive digest too. Finish the guides before release-tooling generates.

If the upstream skill has more or fewer files, correct the numbers written as words: "twelve", "fourteen" and "five recipes" with their list in `common/README.md`, "twelve", "thirteen" and "five recipes" in `yandex/README.md`, "eighteen-file" in `mistral/README.md`.

The Yandex guide says that native import is unverified. Change that only after an import of this very archive.

## New command or option in the upstream runner

Compare the old and the new upstream commit:

```bash
git -C ../claude-brewcode diff <old commit> <new commit> -- skills/brewpage-publish/scripts/brewpage-run.sh skills/brewpage-publish/SKILL.md skills/brewpage-publish/references
```

Then update `qwen/skills/brewpage-publish/scripts/brewpage-native.py` and `mistral/brewpage/skills/brewpage-publish/run.py`, and return the same change for the DeepSeek launcher:

- An option without a value goes into `SWITCHES`. If it is missing, the launcher reads the options in wrong pairs from there on, and later paths are not checked for `.claude`.
- An option with a file or directory goes into `FILE_OPTIONS`. If it is missing, its path is neither checked nor, in Qwen, made absolute.
- A command that has a type word after it, as in `publish file`, goes into `TYPED_COMMANDS`.
- A new command goes into `COMMANDS` of `run.py`. Mistral Vibe refuses unknown commands; the Qwen launcher has no such list.

Add a case for the new option to both isolation checks: one accepted call, and one with a `.claude` path that is refused before the fake `curl` is called. The two launchers treat relative paths differently: Qwen resolves them, Mistral Vibe refuses them.

Read the changed recipes for rules the adapters repeat in their own words: `--no-save --receipt-dir`, `--private-output`, recovery, and the choice between MCP and runner. They stand in the `SKILL.md` of Qwen, Mistral Vibe and SourceCraft.
