"""Join source measurements with editorial notes. Write versioned per-media tables."""
import argparse
import csv
from pathlib import Path
import numpy as np
from segment import ROOT, anchors
from prompts import GROUPS
from motion import motion,model,light

REF=ROOT/'references'
LABELS={'start':'片头','anchor':'历史切换证据','black':'近黑边界','jump':'突变候选','fade':'暗段后渐亮候选','weak':'弱变候选'}
HEADER='编号 媒体 起秒 止秒 秒数 章 拍 情绪解读 段内事件 节拍作用 入镜判据 突变值 运镜推测 轨迹 支持对 总对 局部动作信号 动作窗 景别候选 姿态候选 特效候选 亮度实测 亮度范围 图样秒 候选差值 观察依据 画面摘记 设计解读 改拍测试 复核优先 回看'.split()
SIZE={
    '脸部近景':('让观众读反应','留到视线改变再切，比较只拍说话者的版本'),
    '极近或物件特写':('把注意力压到一个细节','遮去这个细节，检查下一步还能否被预料'),
    '全身全景':('交代动作起点和落点','保留脚下接触点，试删落地后的停顿'),
    '环境远景':('重建人物与场地的比例','先挡掉远景，检查下一镜能否判断出口'),
    '半身中景':('把手势和对方反应放在同一视野','保留手和脸，试把一次反打换成同框'),
    '平面信息':('留出辨认图文的时间','按能否读完决定停留，不沿用动作镜的速度'),
}


def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))


def write(path,head,rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x',encoding='utf-8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(head)
        w.writerows(rows)


def classify(folder):
    seconds=np.load(folder/'pts.npz')['seconds']
    bank=np.load(folder.parent/'clip/labels.npy')
    meta=np.load(folder/'probes.npz')
    more=np.load(folder/'fill.npz')
    feat=np.vstack([t['features'] for t in (meta,more) if len(t['info'])])
    probes=np.vstack([t['info'] for t in (meta,more) if len(t['info'])])
    z=feat/np.linalg.norm(feat,axis=1,keepdims=True)@bank.T
    # Offsets damp the bias toward subtitle / menu and frontal portrait prompts.
    z-=.45*z.mean(0)
    z[:,[5,18,26]]-=.036
    direct={int(r[0]) for r in more['info']}
    found={}
    for sample,row in zip(probes,z):
        k,n,at,err=sample
        ans=[];margin=[];i=0
        for name,g in GROUPS.items():
            values=row[i:i+len(g)]
            i+=len(g)
            a,b=np.argsort(values)[-2:][::-1]
            gap=values[a]-values[b]
            margin.append(f'{gap:.3f}')
            label=list(g)[a]
            if name=='fx' and (gap<.016 or label=='常规光照'):
                label='无强匹配'
            elif name=='pose' and gap<.008:
                label='动作待核'
            elif gap<.005:
                label+=' / '+list(g)[b]
            ans.append(label)
        found[int(k)]=(ans,f'{seconds[int(at)]:.7f}',' '.join(margin),'原片PTS取样' if int(k) in direct else '2Hz代理匹配')
    return found


def narrative(start,end,beats):
    # Endpoints may be rounded, overlapping, or separated by a navigation gap.
    hits=[r for r in beats if start<int(r['end']) and end>int(r['start'])]
    near=not hits
    if near:hits=[min(beats,key=lambda r:min(abs(int(r['end'])-start),abs(int(r['start'])-end)))]
    lead=max(hits,key=lambda r:min(end,int(r['end']))-max(start,int(r['start'])))
    first,last=hits[0],hits[-1]
    mood=first['before']+'→'+last['after']
    if first['before']==last['after']:mood='延续'+last['after']
    return lead, ('近邻' if near else '')+'+'.join(r['beat'] for r in hits),mood


def interpretation(beat,length,med,cam,size,lightcue,signal,incoming):
    focus,test=SIZE.get(size,('保持动作或信息可读','遮去这一镜，再检查前后两镜能否衔接'))
    if '近黑' in lightcue or '落黑' in lightcue:
        focus,test='隔开前后两段信息','分别试硬切和短黑场，比较时间跳跃感'
    elif '瞬亮' in lightcue:
        focus,test='用亮峰标出受力或显现时刻','关掉闪光看动作接触点是否仍清楚'
    elif '疑推近' in cam:
        focus,test='逐渐排除环境干扰','锁住机位重拍一版，比较观众何时注意到关键对象'
    elif '疑拉远' in cam:
        focus,test='逐渐交代周围还有什么','先画结束构图，再裁掉四周看会丢失哪条关系'
    elif '背景向' in cam:
        focus,test='维持运动方向，逐步露出下一处信息','在下一镜保留同一入画边，反转一次比较方向感'
    elif '近定机' in cam and signal:
        focus,test='让局部动作从稳定背景里跳出来','只动一个道具，比较动作结束前后各切一次'
    elif '往复' in cam:
        focus,test='用方向反复表现不稳定','做一版完全稳定的机位，比较冲击点能否读清'
    if length < .60:
        focus='用短插镜强调单一变化'
        test='把这镜延长一倍，比较观众能否复述刚才的变化'
    elif length>max(10,med*3):
        focus='在长段里跟踪注意力交接'
        test='先查遮挡和叠化有没有漏切，再按视线或行动接手处分镜'
    elif size=='平面信息' and incoming!='anchor':
        test='先查是否只有角标或烧录字幕，再试删这一段'
    pace='少于局部中位的一半' if length<med*.5 else '超过局部中位两倍' if length>med*2 else '接近邻镜节奏'
    return f'{pace}，可试着{focus}，服务于「{beat["change"]}」',test


def construct(folder,beats,out,extra):
    name=folder.name
    work=beats[0]['work']
    bv,part=name.split('_p')
    key=work+'P'+part
    meta=np.load(folder/'pts.npz')
    pts=meta['seconds']; idx=meta['pick']
    times=np.r_[pts,meta['duration']]
    data=np.load(folder/'cuts.npz')
    bounds,classes,d,y,white=(data[k] for k in ('bounds','kind','mae','y','white'))
    assert len(y)==len(pts) and bounds[-1]==len(pts)
    flow=model(folder/'flow.bin')
    assert len(flow[0])+1==len(idx)
    assert len(classes)==len(bounds)-1
    visual=classify(folder)
    notes=anchors(folder,pts)
    windows=[]
    for r in extra:
        if r['media']!=name:continue
        stamp=float(r['pts'])
        if r['decision']=='window':
            windows.append((stamp,r['observation']))
            continue
        pos=int(pts.searchsorted(stamp-.001))
        if pos<len(pts) and abs(pts[pos]-stamp)<.001:
            notes[pos]=(r['decision'],r['observation'])
    manual={r['id']:r for r in read(REF/'w19-samples.csv')}
    rows=[];longs=0;noted=0
    lengths=np.diff(times[bounds])
    for k,(a,b,kind) in enumerate(zip(bounds,bounds[1:],classes)):
        sid=f'{key}-S{k+1:04}'
        start,end=times[a],times[b]
        lead,ids,mood=narrative(start,end,beats)
        c,signal,window,ok,total,track=motion(flow,idx,pts,a,b)
        span=end-start
        if not k and start>0:span=end;start=0.
        lumi=light(y[a:b],white[a:b],times[a:b])
        labels,sample,margin,method=visual[k]
        size,pose,fx=labels
        local=[f'{pts[j]:.4f}秒 {text}' for j,(_,text) in notes.items() if a<=j<b]
        basis='机器·'+method
        if local:
            basis+=' + 历史局部'
            if kind=='anchor':
                target=local[0].replace('转为','→').replace('切到','→').replace('转到','→').replace('切至','→').replace('切为','→').split('→')[-1]
                for word in ['极近景','特写','中近景','中远景','近景','中景','全景','远景','较宽构图']:
                    if word in target:
                        size='旧记含'+word
                        break
            pose='参看局部摘记'
            fx='参看摘记及亮度'
        if sid in manual:
            edit=manual[sid]
            size=edit['size']
            pose=edit['observation']
            fx='脸颊粉线' if 22<=k+1<=25 and k+1!=23 else '未单独确认'
            local=[f"{edit['sec']}秒 {pose}"]
            basis='本轮抽看·'+edit['basis']
            margin=''
            sample=edit['sec']
        if not window and b-a>=2 and signal in ('采样不足','遮挡或变化过快，需回放'):
            change=int(d[a+1:b].argmax()+a+1)
            signal=f'未分离运动，镜内峰差 {d[change]:.1f}'
            window=f'{pts[change-1]:.4f}–{pts[change]:.4f}'
        section=[text for sec,text in windows if start<=sec<end]
        if section:
            basis+=' + 跨镜笔记'
            local.extend(section)
        if local:noted+=1
        med=np.median(lengths[max(k-4,0):k+5])
        purpose,test=interpretation(lead,span,med,c,size,lumi,window,kind)
        if sid in manual:
            purpose=manual[sid]['reason']+'。段落作用为'+lead['change']
        if signal.endswith('px') and window and sid not in manual:
            test=f'在 {window} 秒比较{signal.split()[0]}的移动与背景。'+test
        if k and sid not in manual:
            previous=lengths[k-1]
            if span<previous*.48:
                purpose+=f'。比前窗缩短 {previous-span:.2f} 秒，可检查是否在抢反应'
            elif span>previous*2.1:
                purpose+=f'。比前窗多留 {span-previous:.2f} 秒，可检查是否在等结果'
        problems=[]
        if span>10:problems.append('查漏切');longs+=1
        if span<.45:problems.append('短镜')
        if kind=='weak':problems.append('弱边界')
        if ok<max(1,total*.35):problems.append('跟踪弱')
        if not start<=float(sample)<end:raise ValueError((sid,sample,start,end))
        if '/' in size or '/' in pose or pose=='动作待核':problems.append('类别接近')
        if ids.startswith('近邻') or '+' in ids:problems.append('核段界')
        link=f'https://www.bilibili.com/video/{bv}/?p={part}&t={int(start)}'
        row=[sid,name,f'{start:.7f}',f'{end:.7f}',f'{span:.7f}',lead['chapter'],ids,mood,
             lead['observed'],lead['change'],LABELS[kind],f'{d[a]:.2f}',c,track,ok,total,signal,window,
             size,pose,fx,lumi,f'{y[a:b].min():.1f}–{y[a:b].max():.1f}',sample,margin,
             basis,'；'.join(local),purpose,test,'+'.join(problems) or '常规',link]
        assert len(row)==len(HEADER)
        rows.append(row)
    for k in range(0,len(rows),250):
        write(out/key/f'{k+1:04}.csv',HEADER,rows[k:k+250])
    return [key,beats[0]['title'],name,f'{times[-1]:.7f}',len(pts),len(rows),len(visual),noted,longs,
            sum(r[15]>0 and r[14]>=max(1,r[15]*.35) for r in rows)]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cache',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--only',nargs='*',help='e.g. W06 W10')
    args=p.parse_args()
    src=read(REF/'beats.csv')
    history=read(REF/'w10-history.csv')+read(REF/'windows.csv')
    rows=[]
    for name in dict.fromkeys(r['media'] for r in src):
        beats=[r for r in src if r['media']==name]
        if args.only and beats[0]['work'] not in args.only: continue
        r=construct(args.cache/name,beats,args.out,history)
        print(*r,flush=True)
        rows.append(r)
    write(args.out/'index.csv','编号 作品 媒体 时长 解码帧 候选镜 有图样 有摘记 超十秒 有跟踪'.split(),rows)


if __name__=='__main__':main()
