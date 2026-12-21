# BrewPage for Qwen Code

<a href="https://github.com/kochetkov-ma/brewpage-publish-plugins/releases/latest"><img height="18" alt="GitHub release" src="https://img.shields.io/github/v/release/kochetkov-ma/brewpage-publish-plugins"></a>
<a href="https://github.com/kochetkov-ma/brewpage-publish-plugins/blob/main/LICENSE"><img height="18" alt="license MIT" src="https://img.shields.io/badge/license-MIT-green"></a>

Ask Qwen Code to publish a page, a site, a Markdown note or a file, and get an HTTPS link you can send to anyone. [BrewPage](https://brewpage.app) is free to use and needs no account or API key.

## Install

```sh
qwen extensions install https://github.com/kochetkov-ma/brewpage-publish-plugins/releases/download/v1.2.2/brewpage-qwen-1.2.2.zip
```

Accept the prompt and start Qwen Code. `/mcp` shows `brewpage` connected with 13 tools. The extension connects BrewPage's hosted MCP server, `https://brewpage.app/mcp`, and adds a publishing skill for files on your computer.

Updating from an earlier version: run `qwen extensions uninstall brewpage`, then the command above. Your saved history stays.

## Keep your pages

- **Without sign-in**, every new page comes with a private management link and an owner token. Save them: either one lets you change or delete the page, and so can anyone you give them to.
- **With sign-in**, new pages go to your BrewPage account, and you can manage them from any device. In Qwen Code type `/mcp`, choose **brewpage**, then **Authenticate**, and confirm in the browser.

Versions up to 1.1.6 ran the server on your computer. If you signed in there with `brewpage-mcp login`, sign in once more with **Authenticate**: your pages are in the same account. If you set `BREWPAGE_OWNER_TOKEN`, keep that token and give it to Qwen Code when you want to change a page it owns.

## Compatibility

Version 1.2.0 was installed on Qwen Code 0.30.1, where it connected, published and deleted a test page and opened the sign-in page; 1.2.1 and 1.2.2 connect the same way. Any release that loads [Agent Plugins](https://qwenlm.github.io/qwen-code-docs/en/users/extension/agent-plugins/) with Streamable HTTP servers can use it.

The skill publishes local files with Bash, curl, jq and Python 3; on Windows it needs WSL. The MCP tools need none of these. Its history is `~/.qwen/brewpage-publish/.claude/brewpage-history.md`, readable only by you; it never reads another client's history or credentials. `python3 verify-isolation.py --recipes` checks that without any upload.

The files under `skills/brewpage-publish/upstream/` come from the MIT-licensed [claude-brewcode skill](https://github.com/kochetkov-ma/claude-brewcode/tree/main/skills/brewpage-publish); `manifest.json` in the repository records the exact commit and every hash.

## Links

[All BrewPage integrations](https://github.com/kochetkov-ma/brewpage-publish-plugins#integrations) · [MCP server](https://github.com/kochetkov-ma/brewpage-openapi) · [API guide](https://brewpage.app/api) · [info@brewpage.app](mailto:info@brewpage.app)
