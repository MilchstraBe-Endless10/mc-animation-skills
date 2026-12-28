"""Rank visual hypotheses locally. Requires 2 Hz proxy JPEGs, never uploads media."""
from pathlib import Path
import argparse
import time
import av
import numpy as np
import onnxruntime as ort
from segment import luma, segment


def session(path, threads):
    cfg=ort.SessionOptions()
    cfg.intra_op_num_threads=threads
    return ort.InferenceSession(str(path),sess_options=cfg,providers=['CPUExecutionProvider'])


def sample(jpg,stamp,pts,small):
    with av.open(str(jpg)) as movie:
        frame = next(movie.decode(video=0))
        mono=frame.reformat(width=64,height=36,format='gray').to_ndarray().astype('f')
        rgb=frame.reformat(width=224,height=224,format='rgb24').to_ndarray()
    # Confirm the proxy matches a frame inside the window, even when the JPEG
    # is offset by one sample. Do not claim this is an exact source frame.
    i,j=pts.searchsorted([stamp-.54,stamp+.54])
    a=small[i:j,2:-3,2:-2].astype('f')
    b=mono[2:-3,2:-2]
    err=np.abs((a-a.mean((1,2),keepdims=True)) - (b-b.mean())*.86).mean((1,2))
    return rgb,i+int(err.argmin()),float(err.min())


def embed(folder,frames,model):
    start=time.monotonic()
    if not (folder/'cuts.npz').exists():
        segment(folder)
    bounds=np.load(folder/'cuts.npz')['bounds']
    data=np.load(folder/'pts.npz')
    pts=data['seconds']
    times=np.r_[pts,data['duration']]
    small=luma(folder)
    features,info=[],[]
    todo=[]
    def flush():
        if not todo:return
        inputs=np.stack(todo).astype('f')/255
        inputs-=np.array([.48145466,.4578275,.40821073],dtype='f')
        inputs/=np.array([.26862954,.26130258,.27577711],dtype='f')
        features.extend(model.run(None,{'pixel_values':inputs.transpose(0,3,1,2)})[0])
        todo.clear()
    for k,(a,b) in enumerate(zip(bounds,bounds[1:])):
        target=(times[a]+times[b])/2
        n=round(target*2)
        jpg=frames/f'{n+1:07d}.jpg'
        if not jpg.exists():continue
        rgb,at,err=sample(jpg,n*.5,pts,small)
        if not a<=at<b or err>17:continue
        info.append([k,n,at,err])
        todo.append(rgb)
        if len(todo)>=8:flush()
    flush()
    if not info:raise ValueError(f'No matching samples in {frames}')
    np.savez(folder/'probes.npz',info=info,features=features)
    print(folder.name,len(info),'/',len(bounds)-1, round(time.monotonic()-start,1),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache',type=Path)
    parser.add_argument('frames',type=Path)
    parser.add_argument('--threads',type=int,default=2)
    parser.add_argument('--count',type=int,default=1)
    args=parser.parse_args()
    if args.threads < 1 or args.count < 0:
        parser.error('--threads must be >= 1 and --count must be >= 0')
    model=session(args.cache/'clip/vision_model_quantized.onnx',args.threads)
    while True:
        ready=sorted(args.cache.glob('BV*/pts.npz'),key=lambda p:p.stat().st_size)
        for path in ready:
            if not (path.parent/'probes.npz').exists():
                embed(path.parent,args.frames/path.parent.name/'frames_2fps',model)
        if len(ready)>=args.count:break
        time.sleep(5)
