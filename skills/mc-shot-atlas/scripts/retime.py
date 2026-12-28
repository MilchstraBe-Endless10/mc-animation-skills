"""Use relative pacing from a reference window in a different story, never its plot."""
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
import argparse
from atlas import ROOT, INDEX, rows

STORY=ROOT.parent/'mc-animation-storytelling'


def weights(src,n):
    # Resample the cumulative rhythm curve so four shots can guide six new ones.
    def at(i):
        x=Decimal(i*len(src))/n
        whole=int(x)
        return sum(src[:whole],Decimal(0))+(x-whole)*(src[whole] if whole<len(src) else 0)
    return [at(i+1)-at(i) for i in range(n)]


def retime(src,body,target=None,blend=Decimal('.55')):
    lines=body.splitlines()
    parsed={}
    for i,line in enumerate(lines):
        cells=[v.strip() for v in line.strip().strip('|').split('|')]
        if line.strip().startswith('|') and len(cells)==7 and cells[1][:1].isdigit():
            parsed[i]=cells
    if not parsed:raise ValueError('未找到七列镜头表')
    old=[Decimal(c[1]) for c in parsed.values()]
    total=Decimal(str(target)) if target is not None else sum(old)
    if not total.is_finite() or total<=0 or min(old)<=0 or not blend.is_finite() or not Decimal(0)<=blend<=1:
        raise ValueError('总长与起始镜长必须为正，混合比在 0 与 1 之间')
    curve=weights(src,len(old))
    accum=last=Decimal(0)
    for (index,cells),base,w in zip(parsed.items(),old,curve):
        accum+=total*((1-blend)*base/sum(old)+blend*w/sum(curve))
        end=accum.quantize(Decimal('.001'),rounding=ROUND_HALF_UP)
        dur=end-last
        if dur<=0 or dur>=100000:raise ValueError('时长超出故事表范围')
        cells[1]=format(dur,'f').rstrip('0').rstrip('.')
        lines[index]='| '+' | '.join(cells)+' |'
        last=end
    # Production actions may have independent timing constraints.
    return '\n'.join(lines)+'\n\n> 节奏试排稿。核对台词、动作落点、倒计时和正文中的秒数，再导出制作表。\n'


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',help='W19P1')
    p.add_argument('start',type=int)
    p.add_argument('end',type=int)
    p.add_argument('story',help='W01–W20 或自己改过的 Markdown 文件')
    p.add_argument('output',type=Path)
    p.add_argument('--duration',type=Decimal)
    p.add_argument('--blend',type=Decimal,default=Decimal('.55'))
    a=p.parse_args()
    key=a.source.upper()
    if not key.startswith('W') or not key[1:3].isdigit() or key[3:] not in ('P1','P2'):p.error('分 P 格式错误')
    table=list(rows(INDEX/key))
    if not 1<=a.start<=a.end<=len(table):p.error('起止镜号无效')
    part=table[a.start-1:a.end]
    story=Path(a.story)
    if len(a.story)==3 and a.story.upper().startswith('W') and a.story[1:].isdigit():
        story=STORY/'assets'/(a.story.upper()+'.md')
    try:
        body=retime([Decimal(r['秒数']) for r in part],story.read_text(encoding='utf-8-sig'),a.duration,a.blend)
        with a.output.open('x',encoding='utf-8') as f:
            f.write(body+f'> 参考 {key} 第 {a.start}–{a.end} 窗，仅借用时长比例，权重 {a.blend}。\n')
    except (ValueError,OSError,ArithmeticError) as e:p.error(str(e))
    print(a.output)


if __name__=='__main__':main()
