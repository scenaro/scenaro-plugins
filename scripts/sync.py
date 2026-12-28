"""Generate shared plugin fields from plugin.json. Never change server permissions."""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
fields = ('name', 'version', 'description', 'author', 'homepage', 'repository', 'keywords', 'license')


def read(path):
    return json.loads((root / path).read_text())


def sync(write=False):
    base = read('plugin.json')
    if not re.fullmatch(r'(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)', base['version']):
        raise SystemExit('Expected a stable version in plugin.json')
    common = {key: base[key] for key in fields}
    files = {}
    for client in ('cursor', 'claude', 'codex', 'antigravity'):
        path = f'.{client}-plugin/plugin.json'
        files[path] = {**read(path), **common}
    codex = files['.codex-plugin/plugin.json']
    config = base['extensions']['com.openai'].copy()
    codex['interface'] = config.pop('interface')
    codex['extensions']['com.openai'] = config
    claude = files['.claude-plugin/plugin.json'].copy()
    claude.pop('mcpServers')
    claude['icon'] = './.claude-plugin/icon.png'
    files['clients/claude/.claude-plugin/plugin.json'] = claude
    market = read('.claude-plugin/marketplace.json')
    market['plugins'][0].update(name=base['name'], version=base['version'],
                                description=base['description'], source='./clients/claude')
    files['.claude-plugin/marketplace.json'] = market
    files['server.json'] = {**read('server.json'), 'version': base['version']}
    outputs = {path: (json.dumps(data, ensure_ascii=False, indent=2)+'\n').encode()
               for path, data in files.items() if not (root/path).exists() or read(path) != data}
    for src, dst in [('.mcp.json', '.mcp.json'), ('assets/icon.png', '.claude-plugin/icon.png'),
                     ('LICENSE', 'LICENSE')]:
        outputs['clients/claude/'+dst] = (root/src).read_bytes()
    for path, content in outputs.items():
        dest = root/path
        if dest.exists() and dest.read_bytes() == content:
            continue
        if not write:
            raise SystemExit(f'{path} out of sync. Run python3 scripts/sync.py')
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(content)
        print('Updated', path)


if __name__ == '__main__':
    sync(write='--check' not in sys.argv)
