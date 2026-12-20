"""Turn one editable story card into a timed production draft. Python 3.9+."""
import argparse
import csv
import json
import re
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ('主角', '目标', '世界规则', '选项一', '选项二', '场景做法')
BEATS = 'beat_id chapter_id time_range actor action new_information power_change relationship_change environment_change visible_evidence exit_question'.split()
SHOTS = 'shot_id chapter_id beat_id story_job framing camera_position movement screen_direction entry_state exit_state dialogue_or_text sound_intent effect_recipe edit_reason evidence_level time_range duration_s'.split()


def read_card(path):
    body = path.read_text(encoding='utf-8-sig')
    if not body.startswith('# ') or not body.splitlines()[0][2:].strip():
        raise ValueError('第一行应为 # 片名')
    title = body.splitlines()[0][2:].strip()
    params, shots = {}, []
    for n, line in enumerate(body.splitlines(), 1):
        line = line.strip()
        if not line.startswith('|'):
            continue
        cells = [part.strip() for part in line[1:-1].split('|')]
        if not line.endswith('|') or not all(cells):
            raise ValueError(f'第 {n} 行缺列或有空字段')
        if re.fullmatch('[-:]+', cells[0]) or cells[0] in ('改这里', '章节'):
            continue
        if len(cells) == 2 and cells[0] in FIELDS and cells[0] not in params:
            params[cells[0]] = cells[1]
        elif len(cells) == 7 and re.fullmatch(r'\d{1,5}(?:\.\d{1,3})?', cells[1]) and Decimal(cells[1]) > 0:
            shots.append(cells)
        else:
            raise ValueError(f'第 {n} 行格式有误。每镜七列，秒数须为正数，最多三位小数')
    if set(params) != set(FIELDS) or not shots:
        raise ValueError('需要六个改写字段和至少一镜')
    return title, params, shots


def clock(seconds):
    minutes, rest = divmod(seconds, 60)
    return f'{int(minutes):02}:{rest:06.3f}'


def save_csv(path, fields, rows):
    with path.open('x', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def export(card, out):
    title, params, shots = read_card(card)
    beats, cuts, outline = [], [], []
    t = Decimal(0)
    last = None
    chapter = 0
    state = params['目标']
    for i, (name, seconds, actor, camera, action, change, cue) in enumerate(shots, 1):
        if name != last:
            chapter += 1
            last = name
            outline.append(f'\n## C{chapter:02} {name}（{clock(t)} 起）\n')
        start = t
        t += Decimal(seconds)
        span = f'{clock(start)}–{clock(t)}'
        ids = dict(chapter_id=f'C{chapter:02}', beat_id=f'B{i:03}', time_range=span)
        outline.append(f'- {span}　{action} → {change}')
        beats.append(dict(**ids, actor=actor, action=action, new_information=change, visible_evidence=action))
        cuts.append(dict(**ids, shot_id=f'S{i:03}', story_job=change, framing=camera,
                         entry_state=state, exit_state=change, evidence_level='[创]',
                         duration_s=seconds, effect_recipe=cue, edit_reason=f'看到「{change}」后再切'))
        state = change
    # JSON is also valid YAML 1.2. Preserve punctuation and quotes in edited data.
    config = dict(project_id=out.name, title=title, duration_s=float(t), story=params,
                  production=dict(animatic='未开始', review='未开始'))
    out.mkdir(parents=True, exist_ok=False)
    (out/'project.yaml').write_text(json.dumps(config, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    (out/'story-bible.md').write_text(card.read_text(encoding='utf-8-sig'), encoding='utf-8')
    (out/'episode-outline.md').write_text('\n'.join([f'# {title} · {clock(t)}', *outline])+'\n', encoding='utf-8')
    save_csv(out/'beat-sheet.csv', BEATS, beats)
    save_csv(out/'shot-list.csv', SHOTS, cuts)
    return f'{title} · {chapter} 章 · {len(cuts)} 镜 · {t} 秒 · {out}'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', help='W01–W20 或改过的 Markdown 样稿路径')
    p.add_argument('output', type=Path, help='新的项目目录')
    args = p.parse_args()
    source = args.source.upper()
    path = ROOT/'assets'/f'{source}.md' if re.fullmatch('W[0-9]{2}', source) else Path(args.source)
    try:
        print(export(path, args.output))
    except FileExistsError:
        p.error('输出目录已存在。为保留旧稿，请指定新目录')
    except (OSError, ValueError) as exc:
        p.error(str(exc))


if __name__ == '__main__':
    main()
