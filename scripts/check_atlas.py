"""Check coverage, cross-links, boundary lookup, offline viewer and pacing edits."""
import csv
from decimal import Decimal as D
from pathlib import Path
import sys
import json
import tempfile
import subprocess

BASE=Path(__file__).resolve().parents[1]
ROOT=BASE/'skills/mc-shot-atlas'
sys.path.insert(0,str(ROOT/'scripts'))
from atlas import INDEX,read,rows


def check(condition,detail):
    if not condition:raise ValueError(detail)


def cli(script,*args,fail=False):
    p=subprocess.run([sys.executable,'-B',str(script),*map(str,args)],capture_output=True,text=True)
    check((p.returncode!=0)==fail,(args,p.stdout,p.stderr))
    return p.stdout


def main():
    index=list(read(INDEX/'index.csv'))
    beats={(v['work'],v['beat']):v for v in read(ROOT/'references/beats.csv')}
    pending=set(beats)
    keys={r['编号'] for r in index}
    check(keys=={f'W{i:02}P1' for i in range(1,21)}|{'W07P2'},keys)
    count=0
    for m in index:
        key=m['编号']
        end=D(0)
        notes=0
        table=list(rows(INDEX/key))
        for i,r in enumerate(table,1):
            token=key+f'-S{i:04}'
            check(None not in r and None not in r.values() and len(r)==31,token)
            check(r['编号']==token and r['媒体']==m['媒体'],token)
            a,b=map(D,[r['起秒'],r['止秒']])
            check(a==end and b>a and b-a==D(r['秒数']) and a<=D(r['图样秒'])<b,token)
            check(0<=int(r['支持对'])<=int(r['总对']),token)
            check(all(r[k] for k in '运镜推测 景别候选 姿态候选 特效候选 亮度实测 入镜判据 情绪解读 节拍作用 设计解读 改拍测试'.split()),token)
            check(f'?p={key[-1]}&t={int(a)}' in r['回看'],token)
            for bid in r['拍'].replace('近邻','').split('+'):
                pair=(key[:3],bid)
                check(beats[pair]['media']==m['媒体'],pair)
                pending.discard(pair)
            notes+=bool(r['画面摘记'])
            end=b
            count+=1
        check(len(table)==int(m['候选镜'])==int(m['有图样']) and end==D(m['时长']) and notes==int(m['有摘记']),key)
    check(not pending,pending)
    tool=ROOT/'scripts/atlas.py'
    with tempfile.TemporaryDirectory(dir=BASE) as tmp:
        tmp=Path(tmp)
        t=tmp/'review.html'
        cli(tool,'W07P2','--shot',1,'--player',t)
        data=t.read_text(encoding='utf8').split('const data=',1)[1].split(';\nconst el=',1)[0]
        meta,table,start=json.loads(data)
        check(meta['编号']=='W07P2' and start==0,'P2 initial')
        around=tmp/'around.html'
        cli(tool,'W19','--shot',79,'--around',3,'--player',around)
        data=around.read_text(encoding='utf8').split('const data=',1)[1].split(';\nconst el=',1)[0]
        around_meta,around_table,around_start=json.loads(data)
        check(around_table[around_start]['编号']=='W19P1-S0079','player around start')
        check(table[1]['编号'] in cli(tool,'W07P2','--at',table[1]['起秒']),'half open')
        cli(tool,'W07','--at',0,fail=True)
        cli(tool,'W07P2','--at',meta['时长'],fail=True)
        cli(tool,'W07P2','--player',t,fail=True)
        check('手' in cli(tool,'W19','--find','手','--history'),'search')
        out=tmp/'draft.md'
        pace=ROOT/'scripts/retime.py'
        cli(pace,'W19P1',73,82,'W14',out,'--duration','36')
        cli(pace,'W19P1',73,82,'W14',out,fail=True)
        cli(pace,'W19P1',73,82,'W14',tmp/'bad0.md','--duration','0',fail=True)
        cli(pace,'W19P1',73,82,'W14',tmp/'bad1.md','--blend','nan',fail=True)
        cli(pace,'W19P1',82,73,'W14',tmp/'bad2.md',fail=True)
        cli(pace,'W07',1,2,'W14',tmp/'bad3.md',fail=True)
        cli(tool,'ALL','--shot',1,fail=True)
        cli(tool,'W01','--beat','B1',fail=True)
        cli(tool,'W01','--limit',-1,fail=True)
        cli(tool,'W99',fail=True)
        cli(BASE/'skills/mc-animation-storytelling/scripts/draft.py',out,tmp/'v1')
        draft=list(read(tmp/'v1/shot-list.csv'))
        check(len(draft)==6 and sum(D(x['duration_s']) for x in draft)==36,'retime')
        cli(BASE/'scripts/validate_project.py',tmp/'v1')
    print(f'PASS {len(keys)} media, {count} adjacent windows, {len(beats)} beats, search, playback payload and edit/export')


if __name__=='__main__':main()
