"""Fill unmatched 2 Hz probes by decoding a real presentation timestamp within each window."""
from pathlib import Path
import sys
import time
import av
import numpy as np
from embed import session


def fill(d,media,net):
    meta=np.load(d/'pts.npz')
    pts=meta['seconds']
    b=np.load(d/'cuts.npz')['bounds']
    have=set(np.load(d/'probes.npz')['info'][:,0])
    targets={int((a+end-1)//2):i for i,(a,end) in enumerate(zip(b,b[1:])) if i not in have}
    info=[];features=[];frames=[]
    def batch():
        if not frames:return
        x=np.stack(frames).astype('f')/255
        x-=np.array([.48145466,.4578275,.40821073],dtype='f')
        x/=np.array([.26862954,.26130258,.27577711],dtype='f')
        features.extend(net.run(None,{'pixel_values':x.transpose(0,3,1,2)})[0])
        frames.clear()
    with av.open(str(media/(d.name+'.mp4'))) as video:
        stream=video.streams.video[0]
        stream.thread_count=2
        it=iter(())
        prev=-999
        for at,k in sorted(targets.items()):
            if pts[at]-prev>1.8:
                video.seek(int(pts[at]/stream.time_base),stream=stream)
                it=video.decode(stream)
            for frame in it:
                if frame.time<pts[at]-1e-6:continue
                if abs(frame.time-pts[at])>1e-6:
                    raise ValueError((d.name,at,frame.time,pts[at]))
                info.append([k,2*pts[at],at,0])
                frames.append(frame.reformat(width=224,height=224,format='rgb24').to_ndarray())
                if len(frames)>=8:batch()
                prev=frame.time
                break
    batch()
    assert len(info)==len(targets)
    np.savez(d/'fill.npz',info=info,features=features)
    print(d.name,len(info),flush=True)


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache',type=Path)
    parser.add_argument('media',type=Path)
    parser.add_argument('count',type=int)
    args=parser.parse_args()
    if args.count < 1:
        parser.error('count must be >= 1')
    cache,media,count=args.cache,args.media,args.count
    net=session(cache/'clip/vision_model_quantized.onnx',2)
    while True:
        ready=sorted(cache.glob('BV*/probes.npz'))
        for path in ready:
            if not path.with_name('fill.npz').exists():
                fill(path.parent,media,net)
        if len(ready)>=count:break
        time.sleep(5)
