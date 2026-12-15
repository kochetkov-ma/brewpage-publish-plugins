// BrewPage's hosted MCP server: works at once without sign-in; the Plugins page adds an optional account.
import * as mcpClient from '@deepseek-ai/dsh-mcp-client';
import { ACCOUNT_COPY } from './account-copy.js';

const URL = 'https://brewpage.app/mcp';
const GUEST = 'brewpage';
const ACCOUNT = 'brewpage-account';
const SCOPE = 'publications:read publications:write account:read';

export const name = 'brewpage-mcp';
export const inject = ['tools'];

// true: serve without sign-in; false: the account serves; undefined: keep the current choice.
function guestWanted(status) {
  if (status?.state === 'connected') return false;
  if (status?.state === 'waiting-authorization') return status.reason === 'missing';
  return undefined;
}

export async function apply(ctx, config) {
  const { url = URL, toolLoading = 'on-demand' } = config ?? {};
  const server = { transport: 'streamable-http', url, toolLoading, startupTimeoutMs: 30_000 };
  let guest;
  let changes = Promise.resolve();

  async function setGuest(wanted) {
    if (wanted && !guest) {
      guest = ctx.plugin(mcpClient, { ...server, serverName: GUEST });
      await guest.await();
    } else if (!wanted && guest) {
      const previous = guest;
      guest = undefined;
      await previous.dispose();
    }
  }

  // Newer Harness versions show an account on the Plugins page; older ones keep the connection without sign-in.
  ctx.inject(['mcpManager', 'mcpAccounts'], (scope) => {
    const follow = (status) => {
      const wanted = guestWanted(status);
      if (wanted === undefined) return;
      changes = changes.then(() => setGuest(wanted)).catch(error => ctx.logger.warn(error));
    };
    scope.on('mcp-manager/status', (server, status) => {
      if (server === ACCOUNT) follow(status);
    });
    scope.mcpManager.register(ACCOUNT, { ...server, oauth: { credentialKey: 'mcp-client/brewpage', scope: SCOPE } });
    scope.effect(() => scope.mcpAccounts.register({ server: ACCOUNT, packageName: 'dsh-brewpage', copy: ACCOUNT_COPY }), 'brewpage: Plugins page account');
    follow(scope.mcpManager.list().find(entry => entry.name === ACCOUNT)?.status);
  });

  changes = changes.then(() => setGuest(true));
  await changes;
}
