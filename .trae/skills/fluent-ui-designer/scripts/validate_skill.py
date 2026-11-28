#!/usr/bin/env python3
"""Validate the Trae skill structure, local links, catalog integrity, and query smoke tests."""
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
failures = []
passes = []


def check(condition, message):
    (passes if condition else failures).append(message)


required = [
    'SKILL.md',
    'references/platform-router.md',
    'references/design-contract.md',
    'references/motion-and-transitions.md',
    'references/quality-gates.md',
    'references/research-evidence.md',
    'references/coverage-matrix.md',
    'references/catalog.json',
    'references/catalog-meta.json',
    'scripts/query_catalog.py',
    'evals/scenarios.json',
]
for name in required:
    check((ROOT / name).is_file(), f'required file: {name}')

skill = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
front = re.match(r'^---\n(.*?)\n---\n', skill, re.S)
check(front is not None, 'SKILL.md has YAML frontmatter')
if front:
    yaml = front.group(1)
    check(re.search(r'^name:\s*fluent-ui-designer\s*$', yaml, re.M) is not None, 'skill name')
    desc = re.search(r'^description:\s*(.+)$', yaml, re.M)
    check(desc is not None and len(desc.group(1).strip()) <= 200, 'description exists and is <=200 chars')
    check('disable-model-invocation: false' in yaml, 'model invocation enabled')
    check('user-invocable: true' in yaml, 'user invocation enabled')

for file in ROOT.rglob('*.md'):
    text = file.read_text(encoding='utf-8')
    check('/tmp/fluent-handbook' not in text, f'no build-only path in {file.relative_to(ROOT)}')
    for match in re.finditer(r'\[[^\]]*\]\(([^)]+)\)', text):
        target = match.group(1).split('#', 1)[0]
        if not target or target.startswith(('https://', 'http://', 'mailto:')):
            continue
        path = (file.parent / unquote(target)).resolve()
        check(path.exists(), f'local link {file.relative_to(ROOT)} -> {target}')

catalog = json.loads((ROOT / 'references/catalog.json').read_text(encoding='utf-8'))
meta = json.loads((ROOT / 'references/catalog-meta.json').read_text(encoding='utf-8'))
ids = [row.get('id') for row in catalog]
check(len(ids) == len(set(ids)), 'catalog IDs unique')
# 动态自洽校验：不硬编码总数，catalog 与 meta 计数一致即可
check(len(catalog) == meta['counts']['total'], 'catalog total matches meta')
for key, label in [('microsoft-official', 'Microsoft official'), ('external-authority', 'external authority'),
                   ('community', 'community'), ('third-party', 'third-party')]:
    actual = sum(row['authority'] == key for row in catalog)
    check(actual == meta['counts'].get(key), f'{label} count matches meta ({actual})')
check(sum(row['authority'] == 'third-party' for row in catalog) >= 1, 'third-party records explicitly labelled')
required_fields = ['id', 'url', 'summary', 'authority', 'verification', 'group', 'chapters']
for row in catalog:
    check(all(field in row for field in required_fields), f"required fields: {row.get('id')}")
    check(str(row.get('url', '')).startswith('https://'), f"HTTPS URL: {row.get('id')}")
    check(row.get('summary'), f"non-empty summary: {row.get('id')}")
# 所有 md 文件引用到的目录 ID 必须真实存在（防止精简时误删被引用条目）
referenced = set()
for f in ROOT.rglob('*.md'):
    if 'full-backup' in f.name:
        continue
    for m in re.finditer(r'\b([FSME]\d{3})\b', f.read_text(encoding='utf-8')):
        referenced.add(m.group(1))
missing = referenced - set(ids)
check(not missing, f'all referenced IDs exist in catalog (missing: {sorted(missing)})')
for excluded in ['M001', 'M006', 'M008', 'M019', 'M022', 'M023', 'M039']:
    check(excluded not in ids, f'excluded record {excluded} absent')

scenarios = json.loads((ROOT / 'evals/scenarios.json').read_text(encoding='utf-8'))
check(len(scenarios) >= 8, 'at least 8 evaluation scenarios')
for index, scenario in enumerate(scenarios, 1):
    check(all(key in scenario for key in ['id', 'prompt', 'expected', 'forbidden']), f'scenario {index} schema')

for args, expected in [(['--id', 'F421'], 'F421'), (['--group', 'history', '--limit', '12'], 'M016'), (['--platform', 'WPF'], 'M026')]:
    result = subprocess.run([sys.executable, str(ROOT / 'scripts/query_catalog.py'), *args, '--json'], capture_output=True, text=True)
    check(result.returncode == 0, f'query exits successfully: {args}')
    if result.returncode == 0:
        check(expected in result.stdout, f'query returns {expected}: {args}')
        try:
            json.loads(result.stdout)
            check(True, f'query JSON parses: {args}')
        except json.JSONDecodeError:
            check(False, f'query JSON parses: {args}')

result = subprocess.run(
    [sys.executable, str(ROOT / 'scripts/query_catalog.py'), '--q', 'dialog focus', '--limit', '3', '--json'],
    capture_output=True,
    text=True,
)
check(result.returncode == 0, 'multi-keyword ranking query exits successfully')
if result.returncode == 0:
    try:
        payload = json.loads(result.stdout)
        records = payload.get('records', [])
        check(bool(records) and records[0].get('id') == 'F416', 'dialog focus ranks F416 Dialog first')
    except json.JSONDecodeError:
        check(False, 'multi-keyword ranking query JSON parses')

print(f'PASS {len(passes)}')
if '--verbose' in sys.argv:
    for message in passes:
        print('  PASS', message)
if failures:
    print(f'FAIL {len(failures)}')
    for message in failures:
        print('  FAIL', message)
    sys.exit(1)
print('ALL CHECKS PASSED')
