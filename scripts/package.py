"""Validate and package public plugin metadata. No server implementation or credentials."""
from pathlib import Path
import json
import re
import shutil
import zipfile
from sync import sync

sync()

root = Path(__file__).resolve().parents[1]
version = json.loads((root / 'server.json').read_text())['version']
origin = 'https://mcp.scenaro.io'
endpoint = origin + '/mcp'
schema = 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json'
mcp_schema = 'https://agent-plugins.org/schemas/1.0.0/mcp.schema.json'


def load(path):
    return json.loads((root / path).read_text())


def require(condition, message):
    if not condition:
        raise SystemExit(message)


portable = load('plugin.json')
description = portable['description']
require(portable['$schema'] == schema, 'plugin.json schema')
require(set(portable) <= {
    '$schema', 'name', 'version', 'description', 'author', 'homepage',
    'repository', 'license', 'keywords', 'extensions',
}, 'plugin.json has a field Mistral rejects')
require(portable['name'] == 'scenaro' and portable['version'] == version, 'plugin.json identity')
require(120 <= len(description) <= 160, 'description length (Antigravity recommends 120-160)')
vibe = portable['extensions']['ai.mistral.vibe']
require(vibe['schemaVersion'] == 1 and vibe['toolNamespace'] == 'scenaro', 'Mistral extension')

openai = portable['extensions']['com.openai']
require('demo_recording_url' not in openai['review'], 'Keep the unlisted review video out of public packages')
listing = openai['interface']
require(len(listing['displayName']) <= 30 and len(listing['shortDescription']) <= 30, 'listing length')
require(len(listing['longDescription']) <= 4000, 'listing description length')
require(1 <= len(listing['defaultPrompt']) <= 3, 'starter prompts')
require(all(len(prompt) <= 128 for prompt in listing['defaultPrompt']), 'starter prompt length')
cases = openai['review']['test_cases']
require(len(cases['positive']) == 5 and len(cases['negative']) == 3, 'review cases')
require((root / openai['onboardingSkill']).is_file(), 'onboarding skill')
require(openai['publication']['release_notes'], 'release notes')
for locale, text in openai['publication']['translations'].items():
    require(len(text['subtitle']) <= 30 and len(text['description']) <= 4000, locale + ' translation length')

shared = load('mcp.json')
require(shared['$schema'] == mcp_schema and set(shared) == {'$schema', 'mcpServers'}, 'mcp.json schema')
# Exact matches also guarantee that no header or credential is embedded.
require(shared['mcpServers'] == {'scenaro': {'type': 'streamable-http', 'url': endpoint}}, 'mcp.json server')
require(load('.mcp.json') == {'mcpServers': {'scenaro': {'type': 'http', 'url': endpoint}}}, 'Claude MCP config')
require(load('mcp_config.json') == {'mcpServers': {'scenaro': {'serverUrl': endpoint}}}, 'Antigravity MCP config')
require(load('server.json')['remotes'] == [{'type': 'streamable-http', 'url': endpoint}], 'registry remote')


def square(path):
    """OpenAI and Antigravity both require square icons of at least 128 px."""
    data = path.read_bytes()
    if path.suffix == '.png':
        width, height = int.from_bytes(data[16:20], 'big'), int.from_bytes(data[20:24], 'big')
    else:
        box = re.search(r'viewBox="([^"]+)"', data.decode())
        require(box, str(path) + ' viewBox')
        width, height = map(float, box[1].split()[2:])
    return width == height >= 128


for client in ('cursor', 'claude', 'codex', 'antigravity'):
    manifest = load(f'.{client}-plugin/plugin.json')
    for key in ('name', 'version', 'description', 'author', 'homepage', 'repository', 'keywords', 'license'):
        require(manifest.get(key) == portable.get(key), f'{client} {key} differs from plugin.json')
    for key in ('logo', 'icon'):
        if key in manifest:
            require(square(root / manifest[key]), f'{client} {key}')
for key in ('logo', 'logoDark', 'composerIcon', 'composerIconDark'):
    require(square(root / listing[key]), 'listing ' + key)

codex = load('.codex-plugin/plugin.json')
require(codex['interface'] == listing, 'Codex and ChatGPT listings diverged')
require(codex['extensions']['com.openai'] == {k: v for k, v in openai.items() if k != 'interface'},
        'Codex and ChatGPT review details diverged')

market = load('.claude-plugin/marketplace.json')
entry = market['plugins'][0]
require(market['name'] == 'scenaro' and entry['source'] == './clients/claude', 'Claude marketplace')
require(entry['version'] == version and entry['description'] == description, 'Claude marketplace entry')
require(load('.agents/plugins/marketplace.json')['plugins'][0]['source']['path'] == './', 'Codex marketplace')

for path in sorted((root / 'skills').iterdir()):
    text = (path / 'SKILL.md').read_text()
    require(re.match(rf'---\nname: {re.escape(path.name)}\ndescription: \S.{{20,1000}}\n---\n', text), f'skill {path.name}')

licence = root / 'LICENSE'
require(licence.is_file() == ('license' in portable), 'LICENSE file and license field must come together')
assets = sorted(p for p in (root / 'assets').iterdir() if p.suffix in {'.svg', '.png'})
if licence.is_file():
    assets.insert(0, licence)
skills = sorted((root / 'skills').rglob('SKILL.md'))
out = root / '.artifacts'
out.mkdir(exist_ok=True)


def pack(name, files, generated=()):
    with zipfile.ZipFile(out / f'scenaro-{name}-{version}.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, str(path.relative_to(root)))
        for path, content in generated:
            archive.writestr(path, json.dumps(content, indent=2) + '\n')
    print(f'Validated and packaged {name} {version}')


common = [root / 'README.md', *assets, *skills]
pack('cursor', [root / '.cursor-plugin/plugin.json', root / 'mcp.json', *common])
pack('codex', [root / '.codex-plugin/plugin.json', root / '.agents/plugins/marketplace.json', root / '.mcp.json',
               root / 'plugin.json', root / 'mcp.json', *common])
pack('antigravity', [root / '.antigravity-plugin/plugin.json', root / 'mcp_config.json', *common])
pack('agent', [root / 'plugin.json', root / 'mcp.json', root / 'mcp_config.json', *common])

# OpenAI requires OAuth settings on the server entry. The Agent Plugins 1.0.0 schema rejects
# extra keys there, so only the OpenAI upload carries them.
upload = json.loads(json.dumps(shared))
upload['mcpServers']['scenaro']['extensions'] = {'com.openai': {'auth': {
    'type': 'oauth',
    'authorizationUrl': origin + '/oauth/authorize',
    'tokenUrl': origin + '/oauth/token',
    'registrationUrl': origin + '/oauth/register',
    'resource': endpoint,
    # ChatGPT requests exactly these. The consent screen still leaves every write scope unticked.
    # Provider keys and administration stay out: keys must not go through a chat.
    'baseScopes': ['scenaro:read', 'scenaro:write', 'scenaro:publish', 'scenaro:sync',
                   'scenaro:analytics:refresh'],
    'client': {'mode': 'dcr'},
}}}

pack('openai', [root / 'plugin.json', *common], [('mcp.json', upload)])
if 'demo_recording_url' not in openai['review']:
    print('Public archive only. Add the demo URL separately for a private OpenAI submission.')

# The marketplace and directory must both use the reviewed Claude guides.
client = root / entry['source']
branch = out / 'claude-directory'
shutil.rmtree(branch, ignore_errors=True)
paths = ['.claude-plugin/plugin.json', '.claude-plugin/icon.png', '.mcp.json', 'LICENSE', 'README.md']
paths += [str(path.relative_to(root)) for path in skills]
require(set((client / 'skills').glob('*/SKILL.md')) == {client / p.relative_to(root) for p in skills},
        'Claude skill set differs from portable plugin')
for path in paths:
    source = client / path
    if path.endswith('SKILL.md'):
        require(source.read_text().startswith('---\nname: ' + source.parent.name + '\n'),
                f'Claude skill name mismatch: {path}')
    (branch / path).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, branch / path)
with zipfile.ZipFile(out / f'scenaro-claude-{version}.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
    for path in paths:
        archive.write(branch / path, path)
    # In the standalone ZIP, the reviewed plugin is already at the archive root.
    zipped_market = {**market, 'plugins': [{**entry, 'source': './'}]}
    archive.writestr('.claude-plugin/marketplace.json', json.dumps(zipped_market, indent=2) + '\n')
print(f'Validated Claude marketplace and generated claude-directory {version}')
