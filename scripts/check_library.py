"""Offline consistency and end-to-end tests for the MC reference library."""
import csv
import json
import re
import subprocess
import sys
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
STORY = ROOT / 'skills/mc-animation-storytelling'
REF = STORY / 'references'
DRAFT = STORY / 'scripts/draft.py'
VALIDATE = ROOT / 'scripts/validate_project.py'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def run(script, *args, error=None):
    result = subprocess.run([sys.executable, '-B', str(script), *map(str, args)],
                            capture_output=True, text=True)
    if error:
        check(result.returncode and error in result.stderr, result)
    else:
        check(result.returncode == 0, result.stdout + result.stderr)


def seconds(clock):
    minutes, rest = clock.split(':')
    return int(minutes) * 60 + Decimal(rest)


def reference(path):
    text = path.read_text(encoding='utf-8')
    for key in ('选题与剧情方案', '故事架构', '关键镜头卡', '分章节拍表', '迁移练习'):
        check('## ' + key in text, (path, key))
    chapters = re.findall(r'^\| (C\d+) \| B(\d+)(?:–B(\d+))? \|', text, re.M)
    expected = [(c, f'B{b:02}') for c, start, end in chapters
                for b in range(int(start), int(end or start)+1)]
    rows = re.findall(r'^\| (C\d+) · (B\d+) \| \[(?:P(\d+) )?([\d:]+)–([\d:]+)\]\(([^)]+)\)', text, re.M)
    check(rows and expected == [r[:2] for r in rows], (path, 'chapter/beat mismatch'))
    last = {}
    for i, (_, beat, p, start, end, url) in enumerate(rows, 1):
        p = p or '1'
        q = parse_qs(urlsplit(url).query)
        check(beat == f'B{i:02}' and q.get('p', ['1']) == [p] and
              seconds(start) == int(q['t'][0]) and last.get(p, -1) < seconds(start) < seconds(end),
              (path, beat, url, start, end))
        last[p] = seconds(start)
    check(set(last) == ({'1', '2'} if path.stem == 'W07' else {'1'}), path)
    groups = re.findall(r'^\| K(\d+) \| (B\d+) \|', text, re.M)
    check([k for k, _ in groups] == ['1', '2', '3', '4'] and
          all(b in {row[1] for row in rows} for _, b in groups), (path, groups))
    return len(rows), len(groups), len(chapters)


def read_rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def verify(output, count, length, chapters):
    run(VALIDATE, output)
    config = json.loads((output/'project.yaml').read_text(encoding='utf-8'))
    beats = read_rows(output/'beat-sheet.csv')
    shots = read_rows(output/'shot-list.csv')
    check(len(beats) == len(shots) == count, output)
    check(len({s['chapter_id'] for s in shots}) == chapters, output)
    t = Decimal(0)
    for i, (b, s) in enumerate(zip(beats, shots), 1):
        check(b['beat_id'] == s['beat_id'] == f'B{i:03}' and s['shot_id'] == f'S{i:03}'
              and b['chapter_id'] == s['chapter_id'] and s['time_range'] == b['time_range']
              and b['actor'] and b['action'] and s['framing'] and s['effect_recipe']
              and b['new_information'] == s['exit_state'] and s['evidence_level'] == '[创]', (output, i))
        start, end = map(seconds, s['time_range'].split('–'))
        check(start == t and end - start == Decimal(s['duration_s']) > 0, (output, i))
        t = end
    check(t == length == Decimal(str(config['duration_s'])), (output, t))
    return config['title']


def edits(tmp):
    first = tmp/'W19'
    original = (first/'story-bible.md').read_text(encoding='utf-8')
    edited = tmp/'changed.md'
    def change(duration):
        return original.replace('| 培训 | 4 |', '| 新开场 | 40 | 槐芽 | 中景 | 推车 | 入场 | 铃响 |\n'
                                f'| 培训 | {duration} |', 1)
    edited.write_text(change('4.5'), encoding='utf-8')
    run(DRAFT, edited, tmp/'v2')
    verify(tmp/'v2', 7, Decimal('64.5'), 4)
    run(DRAFT, edited, first, error='目录已存在')
    check((first/'story-bible.md').read_text(encoding='utf-8') == original, 'overwritten')
    edited.write_text(change('0'), encoding='utf-8')
    run(DRAFT, edited, tmp/'bad', error='正数')
    check(not (tmp/'bad').exists(), 'partial output')
    bad_cases = [
        ('no_title', original.replace('# 这份工作只需要点头吗', '', 1), '第一行'),
        ('missing_field', original.replace('| 目标 | 替同事看摊十分钟 |\n', '', 1), '六个改写字段'),
        ('bad_row', original.replace('| 培训 | 4 |', '| 培训 | 4 | 多 |', 1), '格式有误'),
        ('negative', original.replace('| 培训 | 4 |', '| 培训 | -1 |', 1), '正数'),
        ('four_decimals', original.replace('| 培训 | 4 |', '| 培训 | 4.1234 |', 1), '三位小数'),
    ]
    for label, text, error in bad_cases:
        bad = tmp/f'bad_{label}.md'
        bad.write_text(text, encoding='utf-8')
        out = tmp/f'bad_{label}_out'
        run(DRAFT, bad, out, error=error)
        check(not out.exists(), label)


def main():
    catalog = (REF/'catalog.md').read_text(encoding='utf-8')
    cards = sorted((REF/'works').glob('W*.md'))
    check(len(cards) >= 20 and {p.stem for p in cards} ==
          {p.stem for p in (STORY/'assets').glob('W*.md')}, 'missing card')
    for md in [ROOT/'README.md', ROOT/'STATUS.md', ROOT/'PROCESS.md', ROOT/'CONTRIBUTING.md',
               *(ROOT/'docs').rglob('*.md'), *(ROOT/'skills').rglob('*.md'),
               *(ROOT/'reference-cards').glob('*.md'), *(ROOT/'projects').rglob('*.md'),
               *(ROOT/'reports').rglob('*.md'), *(ROOT/'templates').rglob('*.md')]:
        for url in re.findall(r'\]\(([^)]+)\)', md.read_text(encoding='utf-8')):
            part = urlsplit(url)
            if not part.scheme and part.path:
                check((md.parent/part.path).is_file(), (md, url))
    for skill in (ROOT/'skills').glob('*/SKILL.md'):
        text = skill.read_text(encoding='utf-8')
        check(text.startswith('---\n') and f'name: {skill.parent.name}' in text, skill)
    run(VALIDATE, ROOT/'templates')
    segments = groups = chapters = 0
    with TemporaryDirectory(dir=ROOT) as temp:
        tmp = Path(temp)
        for i, path in enumerate(cards, 1):
            code = path.stem
            check(code == f'W{i:02}', code)
            b, k, c = reference(path)
            segments += b
            groups += k
            chapters += c
            row, = [line for line in catalog.splitlines() if line.startswith('|') and f'(works/{code}.md)' in line]
            run(DRAFT, code, tmp/code)
            title = verify(tmp/code, 6, Decimal(row.split('|')[-2].strip()), 3)
            check(f'[《{title}》](../assets/{code}.md)' in row, code)
        edits(tmp)
    print(f'PASS {len(cards)} works / {chapters} chapters / {segments} segments / {groups} shot groups')
    print(f'PASS {len(cards)} exports / {len(cards)*6} shots / revision / overwrite protection / bad duration')


if __name__ == '__main__':
    main()
