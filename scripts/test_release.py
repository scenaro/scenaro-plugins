"""Smoke-test distribution archives and version drift without touching the working tree."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

root = Path(__file__).resolve().parents[1]
version = json.loads((root / 'plugin.json').read_text())['version']
for client in ('claude', 'openai', 'cursor', 'agent', 'codex', 'antigravity'):
    path = root / '.artifacts' / f'scenaro-{client}-{version}.zip'
    with zipfile.ZipFile(path) as archive:
        assert archive.testzip() is None, client
        names = archive.namelist()
        assert len(names) == len(set(names))
        guides = [n for n in names if n.endswith('/SKILL.md')]
        assert len(guides) == 5, client
        expected = root / 'clients/claude' if client == 'claude' else root
        for guide in guides:
            assert archive.read(guide) == (expected / guide).read_bytes(), guide
        manifests = [n for n in names if n.endswith('plugin.json')]
        assert manifests and all(json.loads(archive.read(n))['version'] == version for n in manifests)
        for name in names:
            if name.endswith('.json'):
                assert b'demo_recording_url' not in archive.read(name)
        if client == 'claude':
            market = json.loads(archive.read('.claude-plugin/marketplace.json'))
            assert market['plugins'][0]['source'] == './'
            for item in (root / '.artifacts/claude-directory').rglob('*'):
                if item.is_file():
                    assert archive.read(item.relative_to(root / '.artifacts/claude-directory').as_posix()) == item.read_bytes()
        if 'mcp.json' in names:
            remote = json.loads(archive.read('mcp.json'))['mcpServers']['scenaro']
            assert ('extensions' in remote) == (client == 'openai')
            if client == 'openai':
                auth = remote['extensions']['com.openai']['auth']
                assert auth['resource'] == remote['url']
                assert auth['baseScopes'] == ['scenaro:read', 'scenaro:write', 'scenaro:publish',
                                              'scenaro:sync', 'scenaro:analytics:refresh']

with tempfile.TemporaryDirectory() as temp:
    work = Path(temp) / 'plugin'
    shutil.copytree(root, work, ignore=shutil.ignore_patterns('.git', '.artifacts', '__pycache__'))
    target = work / '.cursor-plugin/plugin.json'
    target.write_text(json.dumps({**json.loads(target.read_text()), 'version': '0.0.0-test'}))
    check = subprocess.run([sys.executable, 'scripts/package.py'], cwd=work, capture_output=True)
    assert check.returncode and b'.cursor-plugin/plugin.json out of sync' in check.stderr
    subprocess.run([sys.executable, 'scripts/sync.py'], cwd=work, check=True)
    subprocess.run([sys.executable, 'scripts/sync.py', '--check'], cwd=work, check=True)
print('Six archives verified. Manifest drift detected and repaired in a temporary copy.')
