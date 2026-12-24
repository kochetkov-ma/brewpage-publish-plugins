# BrewPage publishing plugins

<a href="https://www.npmjs.com/package/n8n-nodes-brewpage"><img height="18" alt="npm n8n-nodes-brewpage" src="https://img.shields.io/npm/v/n8n-nodes-brewpage?label=n8n-nodes-brewpage"></a>
<a href="https://github.com/kochetkov-ma/brewpage-publish-plugins/actions/workflows/zapier-app.yml"><img height="18" alt="Zapier app CI" src="https://github.com/kochetkov-ma/brewpage-publish-plugins/actions/workflows/zapier-app.yml/badge.svg"></a>
<a href="https://github.com/kochetkov-ma/brewpage-publish-plugins/releases/latest"><img height="18" alt="GitHub release" src="https://img.shields.io/github/v/release/kochetkov-ma/brewpage-publish-plugins"></a>
<a href="https://github.com/kochetkov-ma/brewpage-publish-plugins/blob/main/LICENSE"><img height="18" alt="license MIT" src="https://img.shields.io/badge/license-MIT-green"></a>

Publish HTML pages, Markdown, files and static sites from AI agents and
automation tools to [BrewPage](https://brewpage.app) and get an HTTPS link back.
No signup or API key. You set how long your publication stays online.

## Integrations

Download the [1.2.4 host packages](https://github.com/kochetkov-ma/brewpage-publish-plugins/releases/tag/v1.2.4)
and verify them against the [asset checksums](SHASUMS256.txt). Every package with an MCP
connection uses the hosted server `https://brewpage.app/mcp`. DeepSeek Harness has its
own releases.
The Agent Plugin and Antigravity packages share recipes for publishing, Page data,
custom domains and ownership. Both can be installed from a local checkout.

| Host | Folder | Install or use | Guide |
| --- | --- | --- | --- |
| Claude Code, Grok Build, Cursor, GitHub Copilot | `agent-plugin/` | In Claude Code, register the local checkout as a marketplace and run `/plugin install brewpage@brewpage`. The skill prefers compatible MCP and can select protected REST before writing. | [README](agent-plugin/README.md) |
| Claude plugin directory | `claude-directory/` | Script-free edition: one Markdown skill and the hosted MCP server; directory listing pending. To try it, run `claude --plugin-dir ./claude-directory` from the checkout. | [README](claude-directory/README.md) |
| Google Antigravity | `integrations/antigravity-plugin/` | From the checkout, run `agy plugin install ./integrations/antigravity-plugin`. Writes use the hosted MCP server; an optional local server, `brewpage-mcp@3.14.0`, is off by default. | [README](integrations/antigravity-plugin/README.md) |
| Qwen Code | `qwen/` | `qwen extensions install https://github.com/kochetkov-ma/brewpage-publish-plugins/releases/download/v1.2.4/brewpage-qwen-1.2.4.zip` | [README](qwen/README.md) |
| DeepSeek Harness | `deepseek/` | `dsh plugin --profile web add dsh-brewpage` | [README](deepseek/README.md), [web guide](https://brewpage.app/deepseek-harness-mcp-server) |
| Mistral Vibe Code | `mistral/` | Unzip `brewpage-vibe-1.2.4.zip` into `~/.vibe/plugins/`, then `/reload-plugins` | [README](mistral/README.md) |
| Kimi Code | `kimi/` | `/plugins install https://github.com/kochetkov-ma/brewpage-publish-plugins/releases/download/v1.2.4/brewpage-kimi-code-1.2.4.zip` | [README](kimi/README.md) |
| Yandex AI Studio | `yandex/` | Import `yandex-brewpage-publish-v1.2.4.zip` in Agent Core > Skills | [README](yandex/README.md) |
| Mistral Work | `common/` | Use `mistral-work-brewpage-publish-v1.2.4.zip` | [SKILL.md](common/mistral-work/SKILL.md) |
| GitVerse skills, `npx skills` agents | `skills/brewpage-publish/` | `npx skills add https://github.com/kochetkov-ma/brewpage-publish-plugins.git --skill brewpage-publish` | [Code-host catalogs](#code-host-catalogs) |
| SourceCraft Code Assistant | `.sourcecraft/skills/brewpage-publish/` | Import in `.sourcecraft/ai.yaml`, then `/brewpage-publish` in the chat | [Code-host catalogs](#code-host-catalogs) |
| Any skill directory or ZIP | `common/` | Use the `brewpage-publish/` folder or `brewpage-publish.zip` (original Claude skill) | [README](common/README.md) |
| n8n (self-hosted) | [n8n-nodes-brewpage](https://github.com/kochetkov-ma/n8n-nodes-brewpage) (own repository) | Settings > Community nodes > install `n8n-nodes-brewpage` | [README](https://github.com/kochetkov-ma/n8n-nodes-brewpage#readme) |
| n8n workflow template | `integrations/n8n-templates/` | Import `brewpage-release-digest.json` as a workflow; no community node or credentials | [README](integrations/n8n-templates/README.md) |
| AnythingLLM | `integrations/anythingllm-skill/` | Publish from an authenticated interactive chat in AnythingLLM 1.20.0. The guide covers direct installation, Hub imports and safe replacement. | [README](integrations/anythingllm-skill/README.md) |
| Zapier | `integrations/zapier-app/` | Source of the Zapier integration; App Directory listing pending | [README](integrations/zapier-app/README.md) |
| Dify | `integrations/dify-plugin/` | Tool plugin: build with `dify plugin package`, then install the `.difypkg` as a local package; Marketplace listing pending | [README](integrations/dify-plugin/README.md) |

> **Remote MCP: sign-in recommended.** Packages that connect `https://brewpage.app/mcp`
> work without signing in, so most AI clients never ask you to. Start sign-in once in
> your client, and the pages you publish there land in your BrewPage account: open
> them on any device and from every signed-in client. Without sign-in, each page is
> kept by an owner token that only that client holds. If the client offers it, start
> sign-in next to BrewPage in its MCP server list (often **Authenticate**). Steps for
> every client: https://brewpage.app/integrations#mcp-sign-in. Mistral Vibe signs in at
> `https://brewpage.app/mcp/account`, which needs an account; its [guide](mistral/brewpage/README.md#keep-your-pages) has the command.

Every package states its pinned host versions, verification records and limits
in its guide. [PROVENANCE.json](PROVENANCE.json) lists the source and release
hashes of the AI-agent packages; the Zapier integration has its own CI workflow
under [`.github/workflows`](.github/workflows), and the n8n node is built and
published from its own repository. These are
independent distributions: a package here does not mean a vendor catalog has
accepted it.

## Code-host catalogs

The repository root carries the publishing skill where code-host skill catalogs
look for it. Both folders are generated by the release tooling from the same
upstream commit as `common/brewpage-publish/`; they differ only in the
User-Agent value.

- `skills/brewpage-publish/`: the twelve canonical files with User-Agent
  `brewpage-gitverse/1.2.4 (+https://brewpage.app)`, the layout of the
  [GitVerse skills catalog](https://gitverse.ru/marketplace/skills) and of
  `npx skills`. The skill uses a compatible connected tool and can run
  `scripts/brewpage-run.sh` with Bash, curl, jq and Python 3 when the host permits HTTPS fallback.
- `.sourcecraft/skills/brewpage-publish/SKILL.md`: a SourceCraft AI skill
  (inputs `path`, `visibility`, `ttl`) that prefers compatible BrewPage MCP with
  the selected owner and verified private result delivery. When permitted, it can select
  protected REST with the same owner before writing. The bundled REST runner sends
  `brewpage-sourcecraft/1.2.4 (+https://brewpage.app)` as its User-Agent. The `upstream/`
  directory contains the runner, recipes and `SKILL.md.source`. The host loads one active `SKILL.md`.

SourceCraft imports a public skill by repository and path in
`.sourcecraft/ai.yaml`:

```yaml
skills:
  - source:
      repo: kochetkov-ma/brewpage-publish-plugins
      path: .sourcecraft/skills/brewpage-publish
```

Neither catalog has listed the skill yet, and no SourceCraft or GitVerse agent
run was performed; the release checks cover the file sets, the SourceCraft
frontmatter and inputs, syntax and the User-Agent values.

## Related

- [brewpage.app](https://brewpage.app): the hosting service; [API guide](https://brewpage.app/api); [OpenAPI docs](https://kochetkov-ma.github.io/brewpage-openapi/)
- [brewpage-openapi](https://github.com/kochetkov-ma/brewpage-openapi): OpenAPI contract and the `brewpage-mcp` MCP server ([npm](https://www.npmjs.com/package/brewpage-mcp))
- [brewpage-action](https://github.com/kochetkov-ma/brewpage-action): GitHub Action that publishes CI artifacts ([Marketplace](https://github.com/marketplace/actions/publish-to-brewpage))
- [brewpage-cookbook](https://github.com/kochetkov-ma/brewpage-cookbook): interactive recipes published on BrewPage
- [brewpage-templates](https://github.com/kochetkov-ma/brewpage-templates): code of the 27 official templates, one HTML file each, such as games, forms, polls and planners that save what visitors enter
- [brewpage-obsidian](https://github.com/kochetkov-ma/brewpage-obsidian): Obsidian plugin that publishes notes ([Obsidian community](https://community.obsidian.md/plugins/brewpage-publisher))
- [brewpage-browser-extension](https://github.com/kochetkov-ma/brewpage-browser-extension): browser extension that publishes pages, selections and files
- [brewpage-codex-plugin](https://github.com/kochetkov-ma/brewpage-codex-plugin): Codex plugin with the publishing skill and remote MCP
- [langchain-brewpage](https://github.com/kochetkov-ma/langchain-brewpage): LangChain tools ([PyPI](https://pypi.org/project/langchain-brewpage/))
- [llama-index-tools-brewpage](https://github.com/kochetkov-ma/llama-index-tools-brewpage): LlamaIndex tool spec ([PyPI](https://pypi.org/project/llama-index-tools-brewpage/))

## Support and license

Questions and problems: [info@brewpage.app](mailto:info@brewpage.app).

MIT; see [LICENSE](LICENSE). The license covers the files in this repository,
not the hosted BrewPage service or vendor products.

---

Also by the author: [Yasna](https://yasna.bot) — personal AI assistant for work and family: reminders, shopping, budget and plans in one chat on Telegram and MAX.
