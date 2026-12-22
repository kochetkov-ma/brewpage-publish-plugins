// Native skill check; run from a directory with the Harness and the dsh-brewpage tarball installed (tools/release/README.md).
import assert from 'node:assert/strict';
import { readFile, readdir } from 'node:fs/promises';
import { join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { Context } from '@deepseek-ai/cordis';
import SkillRegistry from '@deepseek-ai/dsh-skill';
import * as brewpage from 'dsh-brewpage';

const installed = new URL('./node_modules/dsh-brewpage/', import.meta.url);
const upstream = new URL('skills/brewpage-publish/upstream/', installed);
const recipes = ['custom-domain', 'ownership', 'page-data', 'publishing'].map(name => `references/${name}.md`);

const ctx = new Context();
try {
  // GIVEN the native registry plus the installed bundle, without a model adapter.
  await ctx.plugin(SkillRegistry);
  await ctx.plugin(brewpage);

  // WHEN the native provider discovers and loads its packaged skill.
  const skills = await ctx.skills.list({ cwd: process.cwd() });
  const skill = await ctx.skills.get('brewpage-publish', { cwd: process.cwd() });
  const source = await readFile(new URL('SKILL.md', upstream), 'utf8');
  const files = await readdir(upstream, { recursive: true, withFileTypes: true });
  const members = files.filter(file => file.isFile())
    .map(file => relative(fileURLToPath(upstream), join(file.parentPath, file.name))).sort();

  // THEN one invocable skill points to the complete workflow, and the connection is the hosted server.
  assert.deepEqual(skills.map(s => [s.name, s.provider, s.invocation]), [
    ['brewpage-publish', 'brewpage-bundled', { modelInvocable: true, userInvocable: true }],
  ], 'native registry must expose exactly the packaged publishing skill');
  assert.deepEqual(members, ['LICENSE', 'README.md', 'SKILL.md', ...recipes, 'references/reconcile.md', 'scripts/brewpage-lib.sh', 'scripts/brewpage-run.sh',
    'scripts/history.py', 'scripts/publish.mjs'], 'installed source has exactly the twelve canonical members');
  const linked = [...new Set([...source.matchAll(/\]\((references\/[a-z-]+\.md)\)/g)].map(match => match[1]))].sort();
  assert.deepEqual(linked, recipes, 'the installed workflow links its four recipes; ownership.md links reconcile.md');
  assert.match(skill.content, /Read \[the bundled workflow\]\(upstream\/SKILL.md\)/, 'native activation points to the installed workflow');
  assert.match(skill.content, /verified private delivery of any credential-bearing result/, 'native MCP writes enforce the private result boundary');
  assert.match(await readFile(new URL('mcp.js', installed), 'utf8'), /^const URL = 'https:\/\/brewpage\.app\/mcp';$/m, 'the bundle connects the hosted server');
  process.stdout.write('PASS native skill discovery, invocation policy and body loading\n');
} finally {
  await ctx.fiber.dispose();
}
