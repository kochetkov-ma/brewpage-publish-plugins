# BrewPage Publish for Kimi Code

<a href="https://github.com/kochetkov-ma/brewpage-publish-plugins/releases/latest"><img height="18" alt="GitHub release" src="https://img.shields.io/github/v/release/kochetkov-ma/brewpage-publish-plugins"></a>
<a href="https://github.com/kochetkov-ma/brewpage-publish-plugins/blob/main/LICENSE"><img height="18" alt="license MIT" src="https://img.shields.io/badge/license-MIT-green"></a>

Ask Kimi Code to publish a page, a site, a Markdown note or a file, and get an HTTPS link you can send to anyone. [BrewPage](https://brewpage.app) is free to use and needs no account or API key.

## Install

In Kimi Code:

```text
/plugins install https://github.com/kochetkov-ma/brewpage-publish-plugins/releases/download/v1.2.0/brewpage-kimi-code-1.2.0.zip
```

Choose **Trust and install**, then run `/new`. `/mcp` shows `brewpage` connected with 13 tools. The plugin connects BrewPage's hosted MCP server, `https://brewpage.app/mcp`; nothing else runs on your computer. Run the same command with a newer version to update.

## Keep your pages

Every new page comes with a private management link and an owner token. Save them: either one lets you change or delete the page, and so can anyone you give them to. To add a page to your BrewPage account, open https://account.brewpage.app/claim and paste its management link.

Signing in to BrewPage from inside Kimi Code does not work yet. Publishing does not need it.

## Compatibility

Version 1.2.0 was installed on Kimi Code 2.10.0 from its archive, where it connected and published and deleted a test page. It has no upper version limit. The skill asks for visibility and password when you did not name them, and works only through the connected BrewPage tools.

The bundled skill comes from the MIT-licensed [claude-brewcode skill](https://github.com/kochetkov-ma/claude-brewcode/tree/main/skills/brewpage-publish); [source-hashes.json](source-hashes.json) and [directory-manifest.json](directory-manifest.json) record every file and the earlier archives. Kimi's own guides: [plugins](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/plugins.html), [MCP](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/mcp.html).

## Links

[All BrewPage integrations](https://github.com/kochetkov-ma/brewpage-publish-plugins#integrations) · [MCP server](https://github.com/kochetkov-ma/brewpage-openapi) · [API guide](https://brewpage.app/api) · [info@brewpage.app](mailto:info@brewpage.app)
