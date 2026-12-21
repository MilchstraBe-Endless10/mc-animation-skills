"""Validate visual notes, timestamp receipts, queue and offline search."""
from collections import defaultdict
from fractions import Fraction
from check_atlas import ROOT, cli, check
from atlas import INDEX, FIELDS, annotated, read


def main():
    refs = ROOT/'references'
    frame_map = defaultdict(list)
    for f in read(refs/'frame_pts.csv'):
        pts = Fraction(f['PTS'])*Fraction(f['时基'])
        check(abs(pts-Fraction(f['秒'])) < Fraction(1,1000000), f)
        frame_map[f['编号']].append(f['秒'])
    seq = list(read(refs/'continuous.csv'))
    check(len(seq)==len(frame_map)==len({s['编号'] for s in seq}), 'continuous IDs')
    for r in seq:
        g = frame_map[r['编号']]
        check(len(g)==int(r['解码帧数']) and g[0]==r['首PTS'] and g[-1]==r['末PTS'], r)
        check(list(map(float,g))==sorted(set(map(float,g))),r)
        check(r['连续画面记录'] and r['剪接建议'], r)
    todo, count, full = [], 0, 0
    for m in read(INDEX/'index.csv'):
        key = m['编号']
        by_id = {r['编号']:r for r in annotated(key)}
        records = list(read(refs/'checked'/(key+'.csv')))
        check(len(records)==len({r['编号'] for r in records}),key)
        for s in records:
            k = s['编号']
            r = by_id[k]
            check(list(s)==['编号',*FIELDS] and all(s.values()), k)
            a, b = float(r['起秒']),float(r['止秒'])
            g = s['窗内PTS'].split()
            t = list(map(float,g))
            check(len(t)>=1 and t==sorted(t) and a-1e-6<=t[0] and t[-1]<b,k)
            check((a==0 if s['前邻PTS']=='-' else float(s['前邻PTS'])<a),k)
            check((b==float(m['时长']) if s['后邻PTS']=='-' else float(s['后邻PTS'])>=b-1e-6),k)
            if k in frame_map:
                full += 1
                frames = frame_map[k]
                check(set(g)<=set(frames) and (frames[0],frames[-1])==(g[0],g[-1]),k)
            count += 1
        for r in by_id.values():
            if r['姿态候选']=='动作待核':
                todo.append([r[c] for c in ['编号','起秒','止秒','复看范围']])
    check(full==len(seq), 'orphan continuous record')
    check(todo==[list(r.values()) for r in read(refs/'queue.csv')], 'stale queue')
    check(len(todo)==8536,'baseline')
    tool = ROOT/'scripts/atlas.py'
    unseen = sum(r[-1]=='本轮未看' for r in todo)
    pending = sum(r[-1]!='连续缩帧' for r in todo)
    for flag, expected in [('--checked',count),('--remaining',unseen),('--continuous',full),
                           ('--gaps',13041-full),('--pending',pending)]:
        if not expected:
            cli(tool,'ALL',flag,fail=True)
            continue
        check(cli(tool,'ALL',flag,'--limit',1).startswith(f'共 {expected} 条'),flag)
    check('急推' in cli(tool,'W14','--continuous','--shot',97), 'motion evidence')
    cli(tool,'W14','--remaining','--checked',fail=True)
    cli(tool,'W14','--gaps',fail=True)
    check('首末 PTS' in cli(tool,'W14','--shot',53), 'continuous time')
    print('PASS',count,'review records,',full,'continuous reduced windows,',
          sum(map(len,frame_map.values())),'frames,',unseen,'not sampled')


if __name__ == '__main__':
    main()
