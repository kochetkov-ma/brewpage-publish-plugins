# BrewPage for DeepSeek Harness

[中文](#中文)

Ask Harness to publish a page, a site, a Markdown note or a file, and get an HTTPS link you can send to anyone. [BrewPage](https://brewpage.app) is free to use and needs no account or API key.

- "Publish this report on BrewPage and give me the link."
- "Update my BrewPage page: change the date to Friday."
- "Make a sign-up form, publish it, and show me what people entered."

## Install

```sh
dsh plugin --profile web add dsh-brewpage
```

Or in Harness: **Plugins** > **Add plugin**, enter the [npm package](https://www.npmjs.com/package/dsh-brewpage) name `dsh-brewpage`, then **Enable now**.

The command needs [pnpm](https://pnpm.io/installation), like every Harness plugin. If you start Harness with `npx`, put `npx @deepseek-ai/dsh` in place of `dsh`. To update later, run `dsh plugin --profile web update --latest dsh-brewpage`.

To install from GitHub instead, use `github:kochetkov-ma/brewpage-publish-plugins#path:/deepseek` in quotes in place of `dsh-brewpage`.

The plugin connects Harness to BrewPage's hosted MCP server, `https://brewpage.app/mcp`, and adds a publishing skill for files on your computer. Nothing else is installed.

## Keep your pages

- **Without sign-in**, every new page comes with a private management link and an owner token. Save them: either one lets you change or delete the page, and so can anyone you give them to.
- **With sign-in**, new pages go to your BrewPage account, and you can manage them from any device. In Harness 0.2.3 or newer, open **Plugins** > **BrewPage** > **Connect BrewPage** and confirm in the browser. Pages you published earlier stay with their management links.

## Only the MCP server

To connect BrewPage without the plugin, add this to `cordis.patch.yml` in your profile folder (`~/.dsh/profiles/web/`). Sign-in needs the plugin.

```yaml
- insert:
    - id: brewpage
      name: '@deepseek-ai/dsh-mcp-client'
      config:
        serverName: brewpage
        transport: streamable-http
        url: https://brewpage.app/mcp
```

## Compatibility

Works with Harness 0.2.0-rc.2 and newer. Version 1.2.0 was installed and used to publish, read and delete a page on 0.2.0-rc.2, 0.2.1-rc.2, 0.2.2-rc.5, 0.2.3-alpha.4 and 0.3.0-rc.2; details are in the [verification record](https://github.com/kochetkov-ma/brewpage-publish-plugins/blob/main/deepseek/release-1.2.0.json). Versions 1.2.1 and 1.2.2 connect the same way; 1.2.1 adds the install by npm package name.

BrewPage has 13 tools. Harness 0.2.3 and newer list them and load only those a task needs; set `toolLoading: eager` on the `brewpage-mcp` row to load all of them at once.

The skill publishes local files with Bash, curl, jq and Python 3; on Windows it needs WSL. The MCP tools need none of these.

## 中文

让 Harness 把网页、网站、Markdown 或文件发布到 [BrewPage](https://brewpage.app)，即可得到可以分享的 HTTPS 链接。免费使用，无需账号或 API 密钥。

**安装**

```sh
dsh plugin --profile web add dsh-brewpage
```

也可以在 Harness 中打开**插件** > **添加插件**，填入 npm 包名 `dsh-brewpage` 并启用。安装需要 [pnpm](https://pnpm.io/installation)；如果用 `npx` 启动 Harness，请把 `dsh` 换成 `npx @deepseek-ai/dsh`。更新时运行 `dsh plugin --profile web update --latest dsh-brewpage`。

**管理页面**

- **不登录**：每个新页面都会附带私密的管理链接和所有者令牌，请妥善保存。持有其中任意一个的人都可以修改或删除该页面。
- **登录后**：新页面会保存到你的 BrewPage 账号，可在任何设备上管理。在 Harness 0.2.3 及以上版本中打开**插件** > **BrewPage** > **连接 BrewPage**，并在浏览器中确认。

如果只想连接 MCP 服务器，请把上文的 YAML 加入 `~/.dsh/profiles/web/cordis.patch.yml`；登录功能需要安装插件。

## Links

[All BrewPage integrations](https://github.com/kochetkov-ma/brewpage-publish-plugins#integrations) · [MCP server](https://github.com/kochetkov-ma/brewpage-openapi) · [API guide](https://brewpage.app/api) · [info@brewpage.app](mailto:info@brewpage.app) · [MIT license](https://github.com/kochetkov-ma/brewpage-publish-plugins/blob/main/LICENSE)
