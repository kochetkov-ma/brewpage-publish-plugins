# Existing BrewPage publish skill

<a href="https://github.com/kochetkov-ma/brewpage-publish-plugins/releases/latest"><img height="18" alt="GitHub release" src="https://img.shields.io/github/v/release/kochetkov-ma/brewpage-publish-plugins"></a>
<a href="https://github.com/kochetkov-ma/brewpage-publish-plugins/blob/main/LICENSE"><img height="18" alt="license MIT" src="https://img.shields.io/badge/license-MIT-green"></a>

Part of [BrewPage publishing plugins](https://github.com/kochetkov-ma/brewpage-publish-plugins#readme) for [BrewPage](https://brewpage.app).

The 1.2.4 distribution preserves all twelve MIT-licensed files from [brewpage-publish at `f3a7c298886fa7e550b6c1fdb081cf20deab926b`](https://github.com/kochetkov-ma/claude-brewcode/tree/f3a7c298886fa7e550b6c1fdb081cf20deab926b/skills/brewpage-publish) (claude-brewcode v8.3.0), byte for byte.

Use the `brewpage-publish` folder where a provider accepts a skill directory, or upload [brewpage-publish.zip](brewpage-publish.zip) where it accepts a ZIP. The ZIP opens directly to `SKILL.md`, `README.md`, `LICENSE`, `scripts/` and `references/`. The five recipes cover publishing, Page data, custom domains, ownership and an unanswered upload. [manifest.json](manifest.json) records source and artifact hashes.

The generic skill prefers a compatible BrewPage MCP tool with the selected owner and protected delivery of any private result. It can use authorized REST with the same owner if required and selected before writing. An MCP-only request stays pending if the connected tool cannot perform it. Drafts stay local. If a write outcome is uncertain, check the selected owner's receipt or inventory before another write. The [bundled guide](brewpage-publish/README.md) describes the routes and recovery steps.

> **Sign-in recommended.** BrewPage works without signing in, so most AI clients never ask you to. Sign in to BrewPage once in your client, and the pages you publish there land in your BrewPage account: open them on any device and from every signed-in client. Without sign-in, each page is kept by an owner token that only that client holds. Steps for every client: https://brewpage.app/integrations#mcp-sign-in

## Mistral Work

Use [mistral-work-brewpage-publish-v1.2.4.zip](mistral-work-brewpage-publish-v1.2.4.zip). The fourteen files include a root `LICENSE`, the active [SKILL.md](mistral-work/SKILL.md) and twelve files under `upstream/` with the bundled User-Agent `brewpage-mistral-work/1.2.4 (+https://brewpage.app)`. The active skill uses connected BrewPage MCP only and leaves unsupported operations pending. It keeps explicit visibility and password choices, preview, TTL and archive review.

The skill returns the reader link and delivers any private management link or owner key through a verified owner-only channel. Anyone with the management link can edit or delete the publication. Arrange private storage or protected delivery before a write that can issue a key. The skill confirms storage through private readback.

Packaging verified immutable source hashes, the twelve-file generic and fourteen-file Work ZIP roundtrips, shell, Node.js and Python syntax, and embedded credential patterns. Fresh native Work import and publishing remain unverified.

## Historical packages

Work releases 1.0.1 through 1.0.6 and the original `mistral-work-brewpage-publish.zip` remain available. Work 1.0.3 changed the result rule to return the reader and management links. Work 1.0.5 and 1.0.6 kept the preceding portable instruction body and changed the version.

The historical `yandex-brewpage-publish.zip` preserves seven Claude-oriented files in one top-level folder. For connected MCP, use the [current Yandex adapter](../yandex/README.md). A previous eight-file Yandex adapter was imported into a personal AI Studio catalog.

## Related

[All BrewPage integrations](https://github.com/kochetkov-ma/brewpage-publish-plugins#integrations) · [BrewPage](https://brewpage.app) · [API guide](https://brewpage.app/api) · [MCP server](https://github.com/kochetkov-ma/brewpage-openapi)
