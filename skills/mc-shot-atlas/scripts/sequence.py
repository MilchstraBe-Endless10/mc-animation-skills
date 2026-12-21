"""Produce local context strips by decoded presentation time. Requires PyAV + NumPy.
Rows follow the manifest. These are navigation samples only, never an approval.
"""
import argparse
import csv
from pathlib import Path
import av
import numpy as np
from atlas import INDEX, annotated, read


def blocks(path, table, width, n):
    with av.open(str(path)) as video:
        s=video.streams.video[0]
        s.thread_count=2
        it=iter(())
        prior=None
        current=None
        for r in table:
            a,b=float(r['起秒']),float(r['止秒'])
            if current is None or current.time>a+.000001 or a-current.time>1.8:
                video.seek(max(0,int((a-.12)/s.time_base)),stream=s)
                it=iter(video.decode(s))
                current=next(it)
                prior=None
            while current.time<a-.000001:
                prior,current=current,next(it)
            before=prior
            target=np.linspace(a,b,n)
            best=[None]*n
            error=np.full(n,np.inf)
            while current and current.time<b-.000001:
                distances=np.abs(target-current.time)
                for j in np.flatnonzero(distances<error):
                    best[j]=current
                    error[j]=distances[j]
                prior,current=current,next(it,None)
            if best[0] is None:
                raise ValueError(r['编号'])
            frames=[before,*best,current]
            t=[f'{f.time:.7f}' if f else '-' for f in frames]
            img=np.zeros((width*9//16+4,(width+2)*(n+2),3),dtype=np.uint8)
            for j,f in enumerate(frames):
                x=j*(width+2)
                if f:
                    img[2:-2,x:x+width]=f.reformat(width=width,height=img.shape[0]-4,format='rgb24').to_ndarray()
                if j in (0,n+1):img[-3:,x:x+width]=[210,126,30]
            yield r['编号'],t,img


def save(path,strip):
    enc=av.CodecContext.create('mjpeg','w')
    enc.width,enc.height=strip.shape[1],strip.shape[0]
    enc.pix_fmt='yuvj420p'
    import fractions
    enc.time_base=fractions.Fraction(1,1)
    enc.open()
    with path.open('xb') as f:
        for packet in enc.encode(av.VideoFrame.from_ndarray(strip,format='rgb24'))+enc.encode():
            f.write(bytes(packet))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('work',nargs='+')
    p.add_argument('--start',type=int,default=1)
    p.add_argument('--end',type=int,default=99999)
    p.add_argument('--pending',action='store_true',help='原始动作待核项')
    p.add_argument('--remaining',action='store_true',help='原始待核且尚未多点抽看')
    p.add_argument('--width',type=int,default=240)
    p.add_argument('--samples',type=int,default=5)
    p.add_argument('--height',type=int,default=9,help='rows per page')
    a=p.parse_args()
    if a.width%32 and a.width!=240 or a.width<=0 or a.height<1 or a.samples<2:
        p.error('use a positive width divisible by 32 or 240, positive height, samples >=2')
    sources={x['编号']:x for x in read(INDEX/'index.csv')}
    for key in a.work:
        if key not in sources:p.error('use W01P1 ... W20P1, W07P2')
        meta=sources[key]
        path=a.source/(meta['媒体']+'.mp4')
        if not path.is_file():p.error(str(path))
        table=[r for i,r in enumerate(annotated(key),1)
               if a.start<=i<=a.end and (not (a.pending or a.remaining) or r['姿态候选']=='动作待核')
               and (not a.remaining or not r['复看窗内PTS'])]
        if not table:continue
        folder=a.dest/key
        folder.mkdir(exist_ok=False,parents=True)
        with (folder/'pts.csv').open('x',encoding='utf8',newline='') as f:
            w=csv.writer(f)
            w.writerow(['id','page','row','before','inside','after'])
            buf=[]
            for j,(sid,pts,img) in enumerate(blocks(path,table,a.width,a.samples)):
                page=f'{1+j//a.height:03}.jpg'
                w.writerow([sid,page,1+len(buf),pts[0],' '.join(pts[1:-1]),pts[-1]])
                buf.append(img)
                if len(buf)==a.height or j+1==len(table):
                    save(folder/page,np.vstack(buf))
                    f.flush()
                    buf=[]
        print(key,len(table),flush=True)


if __name__=='__main__':main()
