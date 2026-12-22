"""DeepSeek Harness bundle released on its own tag dsh-brewpage@X: vendor, build, check. Usage: README.md."""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))  # also under python3 -I
from release import DEVIATION, RAW, REFERENCE_MEMBERS, CORE_MEMBERS, ROOT, SECRET, UPSTREAM_DIRECTORY, git, sha, swapped, tar_members  # noqa: E402

FOLDER = 'deepseek'
VENDORED = 'skills/brewpage-publish/upstream/'
MEMBERS = CORE_MEMBERS + REFERENCE_MEMBERS


def fail(message):
    sys.exit('FAILED: ' + message)


def run(*command, cwd=None):
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True)
    if result.returncode:
        fail(' '.join(map(str, command)) + '\n' + result.stdout + result.stderr)
    return result.stdout


def load(root):
    version = json.loads((root / 'package.json').read_text())['version']
    return version, json.loads((root / f'release-{version}.json').read_text())


def vendored(upstream, commit, version):
    """{member: bytes} of the publishing skill at commit with this bundle's User-Agent."""
    files = {name: git(upstream, 'show', f'{commit}:{UPSTREAM_DIRECTORY}/{name}') for name in MEMBERS}
    token = re.search(rb'^BP_UA="([^"]+)"$', files['scripts/brewpage-lib.sh'], re.M)[1].decode()
    return {name: swapped(data, token, f'brewpage-deepseek/{version} (+https://brewpage.app)') for name, data in files.items()}


def vendor(root, upstream):
    version, record = load(root)
    for name, data in vendored(upstream, record['upstream_commit'], version).items():
        (root / VENDORED / name).write_bytes(data)
    print(f'VENDORED {len(MEMBERS)} files for {version}')


def verify_sources(root, upstream, record, version):
    for name, data in vendored(upstream, record['upstream_commit'], version).items():
        if (root / VENDORED / name).read_bytes() != data:
            fail('vendored file differs from upstream plus the User-Agent: ' + name)
    for name in ('skills.js', 'mcp.js', 'account-copy.js', 'verify-native.mjs', VENDORED + 'scripts/publish.mjs'):
        run('node', '--check', root / name)
    for path in root.rglob('*'):
        if path.is_file() and path.suffix != '.tgz' and SECRET.search(path.read_bytes()):
            fail('credential pattern in ' + str(path.relative_to(root)))
    run(sys.executable, root / 'verify-isolation.py', '--recipes')


def pack(root, out):
    run('npm', 'pack', '--ignore-scripts', '--pack-destination', out, cwd=root)


def directory_manifest(root):
    names = sorted((path.relative_to(root).as_posix() for path in root.rglob('*') if path.is_file()), key=lambda name: name.split('/'))
    return json.dumps({name: sha((root / name).read_bytes()) for name in names if name != 'directory-manifest.json'}, indent=2) + '\n'


def build(root, upstream):
    version, record = load(root)
    verify_sources(root, upstream, record, version)
    pack(root, root)
    data = (root / f'dsh-brewpage-{version}.tgz').read_bytes()
    record.update(version=version, artifact=f'dsh-brewpage-{version}.tgz', sha256=sha(data), files=len(tar_members(data)),
                  upstream_deviation=DEVIATION)
    (root / f'release-{version}.json').write_text(json.dumps(record, indent=2) + '\n')
    (root / 'directory-manifest.json').write_text(directory_manifest(root))
    print(f'BUILT dsh-brewpage-{version}.tgz {sha(data)} files={record["files"]}')


def check(root, upstream):
    """Rebuild the committed tarball and digests without writing into the checkout."""
    version, record = load(root)
    verify_sources(root, upstream, record, version)
    committed = (root / record['artifact']).read_bytes()
    with tempfile.TemporaryDirectory() as out:
        pack(root, out)
        if tar_members((Path(out) / record['artifact']).read_bytes()) != tar_members(committed):
            fail('the committed tarball differs from its sources')
    if sha(committed) != record['sha256'] or directory_manifest(root) != (root / 'directory-manifest.json').read_text():
        fail('the committed digests differ')
    print(f'CHECKED dsh-brewpage {version} {record["sha256"]}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['vendor', 'build', 'check'])
    parser.add_argument('--upstream', type=Path, required=True, help='local claude-brewcode clone')
    args = parser.parse_args()
    {'vendor': vendor, 'build': build, 'check': check}[args.command](ROOT / FOLDER, args.upstream)


if __name__ == '__main__':
    main()
