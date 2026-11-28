#!/usr/bin/env python3
"""Query the Fluent/Microsoft design catalog without loading it into model context."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / 'references' / 'catalog.json'
META = ROOT / 'references' / 'catalog-meta.json'


def fold(value):
    return str(value or '').casefold()


def matches(value, query, exact=False):
    if not query:
        return True
    if isinstance(value, list):
        value = ' '.join(str(item) for item in value)
    return fold(value) == fold(query) if exact else fold(query) in fold(value)


def search_text(row):
    fields = [
        row.get('id'), row.get('title'), row.get('chinese_title'), row.get('url'),
        row.get('summary'), row.get('group'), row.get('category'), row.get('content_type'),
        row.get('era'), row.get('actual_page_title'), row.get('platforms'), row.get('topics'),
        row.get('use_cases'), row.get('key_points'),
    ]
    return ' '.join(' '.join(v) if isinstance(v, list) else str(v or '') for v in fields).casefold()


SYNONYM_GROUPS = [
    ('dialog', 'dialogs', '对话框'),
    ('focus', 'focused', '焦点'),
    ('drawer', 'drawers', '抽屉'),
    ('navigation', 'nav', '导航'),
    ('button', 'buttons', '按钮'),
    ('motion', 'animation', 'animations', '动效', '动画'),
    ('transition', 'transitions', '转场'),
    ('accessibility', 'a11y', '无障碍'),
    ('responsive', '响应式'),
    ('typography', '排版'),
    ('icon', 'icons', '图标'),
    ('theme', 'themes', '主题'),
]
TERM_ALIASES = {
    term: frozenset(group)
    for group in SYNONYM_GROUPS
    for term in group
}


def aliases(term):
    return TERM_ALIASES.get(term, frozenset((term,)))


def score(row, query):
    if not query:
        return (1 if row.get('curated') else 0, 1 if row.get('verification') == 'verified' else 0)
    q = query.casefold()
    title = fold(row.get('chinese_title'))
    english = fold(row.get('title'))
    topics = fold(row.get('topics'))
    summary = fold(row.get('summary'))
    points = 12 if q == fold(row.get('id')) else 0
    for term in q.split():
        variants = aliases(term)
        points += 8 if any(v in title or v in english for v in variants) else 0
        points += 5 if any(v in topics for v in variants) else 0
        points += 3 if any(v in summary for v in variants) else 0
    points += 4 if q in title or q in english else 0
    points += 2 if row.get('curated') else 0
    points += 1 if row.get('verification') == 'verified' else 0
    return points, 1 if row.get('curated') else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--q', default='', help='Keywords; all whitespace-separated terms must match')
    parser.add_argument('--id', action='append', default=[], help='Exact record ID; repeatable')
    parser.add_argument('--platform', default='', help='Platform substring, e.g. WPF, Teams, Windows')
    parser.add_argument('--group', default='', help='Exact group, e.g. react, history, win32')
    parser.add_argument('--type', default='', help='Content type/category substring')
    parser.add_argument('--chapter', default='', help='Book chapter ID, e.g. c9 or c16')
    parser.add_argument('--authority', default='', help='Exact authority, e.g. microsoft-official')
    parser.add_argument('--era', default='', help='Era substring, e.g. Fluent 1, Preview')
    parser.add_argument('--limit', type=int, default=8, help='Maximum records, 1–50')
    parser.add_argument('--json', action='store_true', help='Emit full matching records as JSON')
    parser.add_argument('--coverage', action='store_true', help='Show coverage counts and audit boundaries')
    args = parser.parse_args()

    if args.coverage:
        meta = json.loads(META.read_text(encoding='utf-8'))
        if args.json:
            print(json.dumps(meta, ensure_ascii=False, indent=2))
        else:
            print('COUNTS', json.dumps(meta['counts'], ensure_ascii=False))
            print('VERIFICATION', json.dumps(meta['verification'], ensure_ascii=False))
            print('GROUPS', json.dumps(meta['groups'], ensure_ascii=False))
            print('BOUNDARY', meta['boundary'])
        return 0

    rows = json.loads(CATALOG.read_text(encoding='utf-8'))
    ids = {value.casefold() for value in args.id}
    terms = args.q.casefold().split()
    selected = []
    for row in rows:
        if ids and fold(row['id']) not in ids:
            continue
        if not matches(row.get('platforms'), args.platform):
            continue
        if not matches(row.get('group'), args.group, exact=True):
            continue
        if not matches(row.get('category', '') + ' ' + row.get('content_type', ''), args.type):
            continue
        if args.chapter and args.chapter not in row.get('chapters', []):
            continue
        if not matches(row.get('authority'), args.authority, exact=True):
            continue
        if not matches(row.get('era'), args.era):
            continue
        text = search_text(row)
        if any(not any(variant in text for variant in aliases(term)) for term in terms):
            continue
        selected.append(row)

    selected.sort(key=lambda row: score(row, args.q), reverse=True)
    limit = max(1, min(args.limit, 50))
    limited = selected[:limit]
    if args.json:
        print(json.dumps({'total_matches': len(selected), 'returned': len(limited), 'records': limited}, ensure_ascii=False, indent=2))
        return 0

    print(f'{len(selected)} matches; showing {len(limited)}')
    for row in limited:
        print(f"\n[{row['id']}] {row['chinese_title']}")
        print(f"  {row['authority']} | {row['group']} | {row.get('content_type') or row.get('category')} | {row['verification']}")
        if row.get('platforms'):
            print('  platforms: ' + ', '.join(row['platforms']))
        if row.get('era'):
            print('  era/status: ' + row['era'])
        if row.get('chapters'):
            print('  chapters: ' + ', '.join(row['chapters']))
        if row.get('summary'):
            print('  ' + row['summary'])
        print('  ' + row['url'])
    if not selected:
        print('Try fewer keywords, another --group/--platform, or --coverage.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
