# BrewPage for Mistral Vibe Code

Ask Vibe to publish a page, a site, a Markdown note or a file, and get an HTTPS link you can send to anyone. [BrewPage](https://brewpage.app) is free to use and needs no account or API key.

## Install

```sh
curl -fsSLO https://github.com/kochetkov-ma/brewpage-publish-plugins/releases/download/v1.2.2/brewpage-vibe-1.2.2.zip
unzip -o brewpage-vibe-1.2.2.zip -d ~/.vibe/plugins
```

Start Vibe, or run `/reload-plugins` in an open session. `/mcp` shows `brewpage` with 13 tools, and the skill is `/brewpage:brewpage-publish`. For one project only, unzip into its `.vibe/plugins/` instead. Run the same commands with a newer version to update.

The plugin connects BrewPage's hosted MCP server, `https://brewpage.app/mcp`, and adds a publishing skill for files on your computer.

## Keep your pages

- **Without sign-in**, every new page comes with a private management link and an owner token. Save them: either one lets you change or delete the page, and so can anyone you give them to.
- **With sign-in**, new pages go to your BrewPage account, and you can manage them from any device. Run this in a terminal and confirm in the browser:

  ```sh
  vibe mcp add brewpage --url https://brewpage.app/mcp/account
  ```

  This address has the same tools but needs a BrewPage account. Vibe then uses it instead of the plugin's own connection and says so at start. To publish without an account again, run `vibe mcp remove brewpage`.

Pages you published earlier stay with their management links. To add one to your account, open https://account.brewpage.app/claim and paste its link.

## Compatibility

On Vibe 3.2.3 the command above opened the sign-in page; version 1.2.0, with the same connection as 1.2.1 and 1.2.2, published and deleted a test page. Mistral calls [plugin support](https://docs.mistral.ai/vibe/code/cli/plugins) experimental. This package is separate from a connector configured in Le Chat.

The skill publishes local files with Bash, curl, jq and Python 3. The MCP tools need none of these. Its history is `~/.vibe/brewpage-publish-state/.claude/brewpage-history.md`, readable only by you; it never reads another client's history or credentials. `python3 '<installed skill directory>/run.py' --check-isolation` checks that without any upload. See the [adapter](skills/brewpage-publish/SKILL.md) for how it chooses between MCP and the local runner.

## License

MIT, see [LICENSE](LICENSE). The files under `skills/brewpage-publish/upstream/` come from the [claude-brewcode skill](https://github.com/kochetkov-ma/claude-brewcode/tree/main/skills/brewpage-publish); the distribution's `manifest.json` records the exact commit and every hash.
