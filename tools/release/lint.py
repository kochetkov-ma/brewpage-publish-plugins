"""CI check of the host packages: manifests, MCP connections, release archives, syntax and isolation. No network."""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REMOTE = 'https://brewpage.app/mcp'
# Oldest local server a package may still name; raise it with the pins.
OLDEST_LOCAL = (3, 14, 0)
MANIFESTS = ('.claude-plugin/marketplace.json', '.cursor-plugin/marketplace.json', 'agent-plugin/plugin.json', 'agent-plugin/.claude-plugin/plugin.json',
             'catalogs/buildwithclaude/.claude-plugin/plugin.json', 'claude-directory/.claude-plugin/plugin.json', 'deepseek/package.json',
             'integrations/antigravity-plugin/plugin.json', 'kimi/brewpage-publish/kimi.plugin.json', 'mistral/brewpage/plugin.json', 'qwen/plugin.json')
# File with an mcpServers map -> field that holds the remote address in that host.
CONNECTIONS = {'agent-plugin/.mcp.json': 'url', 'agent-plugin/mcp.json': 'url', 'agent-plugin/.cursor-plugin/plugin.json': 'url',
               'catalogs/buildwithclaude/.mcp.json': 'url', 'claude-directory/.mcp.json': 'url', 'integrations/antigravity-plugin/mcp_config.json': 'serverUrl',
               'kimi/brewpage-publish/kimi.plugin.json': 'url', 'mistral/brewpage/mcp.json': 'url', 'qwen/mcp.json': 'url'}
GUIDES = ('README.md', 'qwen', 'kimi', 'mistral', 'yandex', 'common', 'agent-plugin', 'integrations', 'claude-directory', 'catalogs', 'deepseek',
          'skills', '.sourcecraft')
# Archive of a package -> (member, its source file); the shipped connection must be the reviewed one.
SHIPPED = {'brewpage-qwen-': ('qwen', 'qwen/mcp.json', 'qwen/mcp.json'), 'brewpage-vibe-': ('mistral', 'brewpage/mcp.json', 'mistral/brewpage/mcp.json'),
           'brewpage-kimi-code-': ('kimi', 'kimi.plugin.json', 'kimi/brewpage-publish/kimi.plugin.json')}


def load(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def run(*command, **env):
    result = subprocess.run(command, cwd=ROOT, env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', **env}, capture_output=True, text=True)
    return [] if result.returncode == 0 else [' '.join(map(str, command)) + '\n' + result.stdout + result.stderr]


def problems():
    for path in MANIFESTS:
        if not load(path).get('name'):
            yield path + ': no name'
    for path, field in CONNECTIONS.items():
        servers = load(path)['mcpServers']
        if servers['brewpage'].get(field) != REMOTE or 'command' in servers['brewpage']:
            yield f'{path}: brewpage must connect {REMOTE}'
        if any('command' in server and not server.get('disabled') for server in servers.values()):
            yield path + ': a local server must be disabled by default'
    tracked = subprocess.run(['git', 'ls-files', '-z', '--', *GUIDES], cwd=ROOT, check=True, capture_output=True, text=True).stdout.split('\0')[:-1]
    for path in tracked:
        # Receipts and kept manifests are history; they keep the versions they recorded.
        if re.search(r'(verification|validation|manifest|release)[^/]*\.json$', path) or path.endswith(('.zip', '.tgz', '.png')):
            continue
        for pin in re.findall(r'brewpage-mcp@(\d+)\.(\d+)\.(\d+)', (ROOT / path).read_text(encoding='utf-8')):
            if tuple(map(int, pin)) < OLDEST_LOCAL:
                yield f'{path}: old pin brewpage-mcp@{".".join(pin)}'
        if path.endswith('.py'):
            compile((ROOT / path).read_text(encoding='utf-8'), path, 'exec')
        if path.endswith(('.mjs', '.cjs')):
            yield from run('node', '--check', path)
        if path.endswith('.sh'):
            yield from run('bash', '-n', path)
    for line in (ROOT / 'SHASUMS256.txt').read_text().splitlines():
        digest, name = line.split('  ')
        for prefix, (folder, member, source) in SHIPPED.items():
            if name.startswith(prefix):
                archive = ROOT / folder / name
                if hashlib.sha256(archive.read_bytes()).hexdigest() != digest:
                    yield name + ': digest differs from SHASUMS256.txt'
                if zipfile.ZipFile(archive).read(member) != (ROOT / source).read_bytes():
                    yield f'{name}: {member} differs from {source}; build a release'
    for package in ('qwen', 'deepseek'):
        yield from run(sys.executable, f'{package}/verify-isolation.py', '--recipes')
    with tempfile.TemporaryDirectory() as home:
        yield from run(sys.executable, 'mistral/brewpage/skills/brewpage-publish/run.py', '--check-isolation', VIBE_HOME=home + '/vibe')


if __name__ == '__main__':
    found = list(problems())
    print('\n'.join(found) or f'OK {len(MANIFESTS)} manifests, {len(CONNECTIONS)} MCP connections, archives, syntax and isolation')
    sys.exit(bool(found))
