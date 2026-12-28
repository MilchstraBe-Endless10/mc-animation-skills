"""Find candidate boundaries from decoded timestamps and local temporal contrast."""
import csv
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def luma(folder):
    return np.memmap(folder/'small.y', mode='r', dtype='u1').reshape(-1,36,64)


def anchors(folder, pts):
    found = {}
    with (ROOT/'references/anchors.csv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f):
            if r['media'] != folder.name:
                continue
            stamp = float(r['pts'])
            j = int(pts.searchsorted(stamp))
            j = min([max(0,j-1),min(len(pts)-1,j)],key=lambda k:abs(pts[k]-stamp))
            if abs(pts[j]-stamp) < .001:
                found[j] = r['decision'],r['observation']
    return found


def score(x):
    diffs, y, white = [], [], []
    for i in range(0,len(x),400):
        a = x[max(0,i-1):i+400,3:-4,2:-2].astype('f')
        diffs.extend(np.abs(np.diff(a,axis=0)).mean((1,2)))
        chunk = a[1:] if i else a
        y.extend(chunk.mean((1,2)))
        white.extend((chunk>214).mean((1,2)))
    return np.array([0,*diffs]),np.array(y),np.array(white)


def segment(folder):
    meta = np.load(folder/'pts.npz')
    pts = meta['seconds']
    x = luma(folder)
    assert len(x)==len(pts)
    old = anchors(folder,pts)
    d,y,white = score(x)
    cuts={0:'start'}
    back=np.maximum.accumulate(np.where(y>21,np.arange(len(y)),-1))
    for i in np.flatnonzero((d>=6) & (d>=np.roll(d,1)) & (d>=np.roll(d,-1))):
        if i < 1 or i+1>=len(d): continue
        lo=max(0,i-5)
        hi=min(len(d),i+6)
        local=np.median(np.r_[d[lo:i],d[i+1:hi]])
        if d[i]<local*1.8+3: continue
        # Distinguish return flashes from persistent frame changes.
        patch=x[lo:hi,3:-4:2,2:-2:2].astype('f')
        a=patch[:i-lo].mean(0)
        b=patch[i-lo:].mean(0)
        delta=np.abs(a-b).mean()
        if delta < .47*d[i] or np.abs(patch[-1]-patch[0]).mean()<.29*d[i]: continue
        if y[i]<21 or y[i-1]<21:
            cuts[i]='black'
        elif d[i]>max(11,local*3+3) and delta>.64*d[i]:
            cuts[i]='jump'
        else:
            cuts[i]='weak'
    # Place a navigation marker on emergence from a sustained dark gap.
    for i in np.flatnonzero((y[1:]>21)&(y[:-1]<=21))+1:
        if back[i-1]>=0 and pts[i]-pts[back[i-1]]>.28 and not any(k in cuts for k in range(max(0,i-5),i+6)):
            cuts[int(i)]='fade'
    for k,(v,_) in old.items():
        if v=='cut': cuts[k]='anchor'
        elif v=='no' and k: cuts.pop(k,None)
    ordered=[]
    for i in sorted(cuts):
        if ordered and pts[i]-pts[ordered[-1]]<.14:
            prev=ordered[-1]
            if prev==0 or cuts[prev]=='anchor':continue
            if cuts[i]!='anchor' and d[i]<=d[prev]:continue
            ordered.pop()
        ordered.append(i)
    bounds=ordered+[len(pts)]
    np.savez(folder/'cuts.npz',bounds=bounds,kind=[cuts[i] for i in ordered],mae=d,y=y,white=white)
    return len(ordered)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folders', nargs='+', type=Path)
    args = parser.parse_args()
    for folder in args.folders:
        print(folder.name,segment(folder))
