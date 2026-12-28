---
last_updated: "2026-12-17"
update_every: 10d
---

# BrewPage Publish Plugins contributor guidance

[README.md](README.md) describes the distributions; the [release playbook](tools/release/README.md) owns generation, verification and directory packaging. The shared skill comes from `claude-brewcode`: fix its source there and regenerate the applicable package intentionally. Do not edit vendored skills, archives, checksums or provenance by hand.

- For the Claude directory edition, run `python3 -B tools/release/directory_text.py` to validate the text. Follow its section of the release playbook for directory edits and versioning. Do not change the directory package as part of an unrelated setup edit.
- For Dify and Zapier, use their scoped checks in [Dify CI](.github/workflows/dify-plugin.yml) and [Zapier CI](.github/workflows/zapier-app.yml).
- Keep credentials out of instructions and packages. Publishing, tagging and directory submissions are separate release actions.
