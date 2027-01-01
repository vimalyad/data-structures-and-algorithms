"""Rebuild the Markdown catalog from source paths and the reviewed archive labels."""
import argparse
import csv
import os
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true', help='fail if generated files are stale')
args = parser.parse_args()
stale = []
formats = {'.java': 'Java', '.ts': 'TypeScript', '.rb': 'Ruby', '.md': 'Markdown', '.txt': 'Text'}
guide = Path('docs/problem-index.md')
chronology = Path('leetcode/README.md')


def publish(path, lines):
    text = '\n'.join(lines).rstrip() + '\n'
    if path.exists() and path.read_text(encoding='utf-8') == text:
        return
    if args.check:
        stale.append(str(path))
    else:
        path.write_text(text, encoding='utf-8')


def link(page, target, label):
    url = quote(os.path.relpath(target, page.parent), safe='/.-_')
    return f'[{label}]({url})'


def natural(value):
    return re.sub(r'\d+', lambda m: m[0].zfill(8), str(value).lower())


def display(path):
    return re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', path.stem.replace('_', ' ')).strip()


def heading(label):
    return label.lower().replace(' ', '-')


def toc(groups):
    return ' · '.join(f'[{title}](#{heading(title)})' for title in sorted(groups))


with open('scripts/archive.tsv', encoding='utf-8') as source:
    entries = {row['path']: row for row in csv.DictReader(source, delimiter='\t')}
topics = defaultdict(list)
months = defaultdict(list)
for file in sorted(Path('leetcode').glob('[0-9]*/*/**/*'), key=natural):
    if not file.is_file() or file.suffix not in formats:
        continue
    key = file.relative_to('leetcode').as_posix()
    row = entries.pop(key, {})
    topic = row.get('topic', 'Unclassified')
    title = row.get('title', display(file))
    if not row:
        print(f'Add a topic and title in scripts/archive.tsv for {key}')
    year, month = file.parts[1:3]
    months[(year, month)].append((file, title, topic))
    topics[topic].append((file, title, year + '-' + month[:2]))
if entries:
    raise SystemExit('Missing archive paths: ' + ', '.join(entries))

core = defaultdict(list)
for group in ('data-structures', 'algorithms'):
    for folder in sorted(Path(group).iterdir()):
        if not folder.is_dir():
            continue
        label = folder.name.replace('-', ' ').capitalize()
        for file in sorted(folder.rglob('*.java'), key=natural):
            core[label].append(file)

counts = Counter(file.suffix for rows in months.values() for file, _, _ in rows)
total = sum(map(len, core.values()))
home = Path('README.md')
stats = [
    '<!-- stats -->',
    '| Collection | Java | Ruby | TypeScript |',
    '| --- | ---: | ---: | ---: |',
    f'| Topic examples | {total} | 0 | 0 |',
    f"| Practice archive | {counts['.java']} | {counts['.rb']} | {counts['.ts']} |",
    f"| **Total** | **{total + counts['.java']}** | **{counts['.rb']}** | **{counts['.ts']}** |",
    '',
    f"The archive spans **{len(months)} months** and also contains {counts['.md']} Markdown files and {counts['.txt']} text files. Counts refer to files, including helpers and alternate solutions. They do not measure unique problems or consecutive days.",
    '<!-- /stats -->'
]
original = home.read_text(encoding='utf-8')
before, after = original.split('<!-- stats -->')
publish(home, [before + '\n'.join(stats) + after.split('<!-- /stats -->')[1]])

timeline = ['# Practice archive', '', 'Browse the original year and month groupings or use the [topic index](../docs/problem-index.md#practice-by-topic). The archive includes LeetCode, GeeksforGeeks and other exercises. Dates and filenames come from the original folders.', '',
            '| Month | Java | Ruby | TypeScript | Notes and text |', '| --- | ---: | ---: | ---: | ---: |']
sections = []
for (year, month), rows in months.items():
    name = month.split('-', 1)[1].capitalize() + ' ' + year
    c = Counter(file.suffix for file, _, _ in rows)
    timeline.append(f"| [{name}](#{heading(name)}) | {c['.java']} | {c['.rb']} | {c['.ts']} | {c['.md'] + c['.txt']} |")
    sections.extend(['', '## ' + name, '', '| Exercise or note | Topic | File |', '| --- | --- | --- |'])
    for file, title, topic in rows:
        label = '/'.join(file.parts[3:])
        sections.append(f'| {title} | [{topic}](../docs/problem-index.md#practice-{heading(topic)}) | {link(chronology, file, label)} |')
publish(chronology, timeline + sections)

index = ['# Problem index', '', '[Practice by topic](#practice-by-topic) · [Chronological archive](../leetcode/) · [Complexity notes](complexity-analysis.md)', '',
         'Labels describe the subject of each file. Some entries are helpers, experiments or alternate versions. Use the browser’s Find command to search by title or filename.', '', '## Topic examples', '', toc(core)]
for label in sorted(core):
    index.extend(['', '### ' + label, ''])
    for file in core[label]:
        index.append('- ' + link(guide, file, str(file.relative_to(Path(*file.parts[:2])))))
index.extend(['', '## Practice by topic', '', ' · '.join(f'[{t}](#practice-{heading(t)})' for t in sorted(topics))])
for topic in sorted(topics):
    index.extend(['', '### Practice ' + topic.lower(), '', '| Exercise or note | Month | File |', '| --- | --- | --- |'])
    for file, title, date in sorted(topics[topic], key=lambda r: (r[1].casefold(), r[2])):
        index.append(f'| {title} | {date} | {link(guide, file, file.name)} |')
publish(guide, index)
if stale:
    raise SystemExit('Regenerate with python3 scripts/build_index.py: ' + ', '.join(stale))
print(f'{total} topic examples and {sum(counts.values())} archive files indexed.')
