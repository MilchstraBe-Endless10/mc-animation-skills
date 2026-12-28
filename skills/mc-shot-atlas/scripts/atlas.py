"""Offline reference query and review. Standard library, Python 3.9+."""
import argparse
import csv
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
INDEX=ROOT/'references'/'shots'


def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f)


def rows(folder):
    for file in sorted(folder.glob('*.csv')):
        yield from read(file)


FIELDS = '前邻PTS 窗内PTS 后邻PTS 景别 运镜线索 人物与动作 视觉效果 转场判断 剧情节拍 情绪解读 设计理由'.split()


def annotated(key):
    samples = {r['编号']: r for r in read(ROOT/'references/checked'/(key+'.csv'))}
    sequences = {r['编号']: r for r in read(ROOT/'references/continuous.csv')}
    for row in rows(INDEX/key):
        sample = samples.get(row['编号'], {})
        seq = sequences.get(row['编号'], {})
        row['复看范围'] = '连续缩帧' if seq else '多点抽看' if sample else '本轮未看'
        for field in FIELDS:
            row['复看'+field] = sample.get(field, '')
        for field in ['首PTS', '末PTS', '解码帧数', '连续画面记录', '剪接建议']:
            row[field] = seq.get(field, '')
        yield row


def search_text(r):
    if not r['复看窗内PTS']:
        return ' '.join(r.values())
    return ' '.join(v for k,v in r.items() if k.startswith('复看') or k in
                    ['编号','章','拍','连续画面记录','剪接建议','媒体'])


def matches(table, a):
    for n,r in enumerate(table,1):
        if a.shot and n!=a.shot:continue
        if a.at is not None and not float(r['起秒'])<=a.at<float(r['止秒']):continue
        if a.beat and a.beat.upper() not in r['拍']:continue
        if a.checked and not r['复看窗内PTS']:continue
        if a.continuous and not r['连续画面记录']:continue
        if a.gaps and r['连续画面记录']:continue
        if a.pending and (r['姿态候选']!='动作待核' or r['连续画面记录']):continue
        if a.remaining and (r['姿态候选']!='动作待核' or r['复看窗内PTS']):continue
        if a.find and not all(term in search_text(r) for term in a.find):continue
        if a.min_seconds and float(r['秒数'])<a.min_seconds:continue
        if a.history and not r['画面摘记']:continue
        yield n-1


def select(table, a):
    for n in matches(table,a):
        for j in range(max(0,n-a.around),min(n+a.around+1,len(table))):
            yield j


def explain(r,beats):
    if r.get('复看窗内PTS'):
        extra = (f"  连续缩帧 {r['解码帧数']} 帧　{r['连续画面记录']}　{r['剪接建议']}"
                 if r['连续画面记录'] else "  点间动作与切法待连续复核")
        return '\n'.join([
            f"{r['编号']}  {r['起秒']}–{r['止秒']} 秒  {r['章']} {r['拍']}  {r['回看']}",
            (f"  连续缩帧 · 首末 PTS　{r['首PTS']}–{r['末PTS']}" if r['连续画面记录']
             else f"  多点抽看 · 抽样 PTS　{r['复看窗内PTS']}"),
            f"  画面　{r['复看景别']} · {r['复看运镜线索']} · {r['复看人物与动作']}",
            f"  效果　{r['复看视觉效果']}　转场初判　{r['复看转场判断']}",
            extra,
            f"  节拍与情绪解读　{r['复看剧情节拍']} · {r['复看情绪解读']}",
            f"  设计假说　{r['复看设计理由']}"])
    scope=beats[r['编号'][:3],r['拍'].replace('近邻','').split('+')[0]]
    return '\n'.join([
        f"{r['编号']}  {r['起秒']}–{r['止秒']} 秒  {r['章']} {r['拍']}  {r['回看']}",
        f"  观察依据　{r['观察依据']}　{r['画面摘记'] or '无单独画面摘记'}",
        f"  入镜　{r['入镜判据']}　亮度　{r['亮度实测']}　局部位移　{r['局部动作信号']} {r['动作窗']}",
        f"  候选　{r['运镜推测']}（{r['支持对']}/{r['总对']}） · {r['景别候选']} · {r['姿态候选']} · {r['特效候选']}",
        f"  段落　{r['段内事件']} → {r['节拍作用']}　{r['情绪解读']}　{scope['purpose']}",
        f"  设计假说　{r['设计解读']}",
        f"  改拍　{r['改拍测试']}　回查　{r['复核优先']}"])


def run():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('work',help='W01 … W20, W07P1, W07P2 or ALL',type=str.upper)
    group=p.add_mutually_exclusive_group()
    group.add_argument('--shot',type=int)
    group.add_argument('--at',type=float)
    p.add_argument('--around',type=int,default=0)
    p.add_argument('--find',action='append',help='can repeat to combine filters')
    p.add_argument('--beat')
    p.add_argument('--history',action='store_true',help='only with local observations')
    mode=p.add_mutually_exclusive_group()
    mode.add_argument('--checked',action='store_true',help='有直接画面记录，含连续缩帧')
    mode.add_argument('--gaps',action='store_true',help='整条时间轴尚缺连续记录的区间')
    mode.add_argument('--pending',action='store_true',help='原动作待核且尚缺连续记录，含旧抽点')
    mode.add_argument('--continuous',action='store_true',help='本轮逐张看过连续缩帧')
    mode.add_argument('--remaining',action='store_true',help='原动作待核且本轮未抽看')
    p.add_argument('--min-seconds',type=float)
    p.add_argument('--limit',type=int,default=8,help='0 for every match')
    p.add_argument('--csv',type=Path,help='new file, all matches')
    p.add_argument('--player',type=Path,help='standalone offline HTML with all shots of one media')
    a=p.parse_args()
    if a.limit<0 or a.around<0:p.error('数值不能为负数')
    if a.work=='W07' and (a.at is not None or a.shot or a.player):p.error('请单独选 W07P1 或 W07P2')
    if a.work=='ALL' and (a.at is not None or a.shot or a.player):p.error('定位时请指定一部作品')
    if a.beat and not re.fullmatch('B[0-9]{2}',a.beat.upper()):p.error('节拍格式如 B02')
    chosen=[v for v in read(INDEX/'index.csv') if a.work in ('ALL',v['编号'],v['编号'][:3])]
    if not chosen:p.error('找不到作品')
    beats={(r['work'],r['beat']):r for r in read(ROOT/'references/beats.csv')}
    result=[]
    player_bundle=None
    for meta in chosen:
        table=list(annotated(meta['编号']))
        hits=list(matches(table,a))
        if not hits:continue
        subset=sorted(set(select(table,a)))
        result.extend(table[n] for n in subset)
        if a.player and player_bundle is None:
            player_bundle=(meta,table,hits[0])
    if not result:p.error('未匹配任何镜头，请检查分 P、时间或筛选条件')
    try:
        if a.player:
            html=(ROOT/'assets/review.html').read_text(encoding='utf8')
            meta,table,start=player_bundle
            bundle=json.dumps([meta,table,start],ensure_ascii=False).replace('<',r'\u003c')
            with a.player.open('x',encoding='utf8') as f:
                f.write(html.replace('/*DATA*/null',bundle))
        if a.csv:
            with a.csv.open('x',encoding='utf-8-sig',newline='') as f:
                w=csv.DictWriter(f,fieldnames=list(result[0]))
                w.writeheader()
                w.writerows(result)
    except OSError as err:p.error(str(err))
    print(f'共 {len(result)} 条。区间是切镜候选，段内事件和情绪只作上下文。')
    if not a.player:
        for r in result[:a.limit or None]:
            print(explain(r,beats))


if __name__=='__main__':run()
