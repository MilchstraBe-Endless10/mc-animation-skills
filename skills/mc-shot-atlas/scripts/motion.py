"""Summarize flow without assuming that all the scene motion comes from a camera."""
import numpy as np
import warnings

GRID=np.array([(x-64,y-36) for y in range(10,63,13) for x in range(10,119,12)],'f')
OUTER=(np.abs(GRID[:,0])>=42)|(np.abs(GRID[:,1])>=26)
DEN=(GRID**2).sum(1)


def name(x,y):
    return ('右' if x>0 else '左') if abs(x)>abs(y) else ('下' if y>0 else '上')


def model(path):
    v=np.memmap(path,mode='r',dtype='f').reshape(-1,50,2)
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore',message='All-NaN slice encountered')
        # Translation, radial change and rotation around the image centre.
        center=np.nanmedian(v[:,OUTER],axis=1)
        u=v-center[:,None,:]
        scale=np.nanmedian(((u*GRID).sum(2)/DEN)[:,OUTER],axis=1)
        spin=np.nanmedian(((u[:,:,1]*GRID[:,0]-u[:,:,0]*GRID[:,1])/DEN)[:,OUTER],axis=1)
        pred=center[:,None,:]+scale[:,None,None]*GRID+spin[:,None,None]*np.c_[-GRID[:,1],GRID[:,0]]
        rem=v-pred
        valid=np.isfinite(rem[:,:,0])
        inlier=(np.linalg.norm(rem,axis=2)<.9)&OUTER
        trust=(inlier.sum(1)>=10)&(inlier.sum(1)>=.6*valid[:,OUTER].sum(1))
        # Require support from both sides. A single passing subject is insufficient.
        for side in (GRID[:,0]<0,GRID[:,0]>0):
            trust &= (inlier&side).sum(1)>=3
    return center,scale,spin,trust,rem


def motion(m,idx,pts,a,b):
    i,j=idx.searchsorted([a,b])
    stop=j-1
    if stop<=i:
        return '短窗待核','采样不足','',0,0,''
    xy,z,r,ok,u=(arr[i:stop] for arr in m)
    count=int(ok.sum())
    ratio=round(count/len(ok),2)
    if not count:
        return '背景匹配不足','遮挡或变化过快，需回放','',0,len(ok),''
    vals=np.column_stack((xy,z*48,r*48))[ok]
    dominant=np.abs(vals).sum(0).argmax()
    sig=vals[:,dominant]
    total=np.abs(sig).sum()
    delta=sig.sum()
    if ratio<.35:
        camera='局部可跟踪，方向待核'
    elif total/count<.115 and total<2.3:
        camera='近定机'
    elif abs(delta)<total*.44:
        camera='往复或震动'
    elif dominant==2:
        camera='扩张，疑推近' if delta>0 else '收缩，疑拉远'
    elif dominant==3:
        camera='画面顺旋' if delta>0 else '画面逆旋'
    else:
        camera='背景向'+name(*vals[:,:2].sum(0))+'移'
    path=' '.join(f'{label}{v:+.1f}' for label,v in zip(['x','y','径','旋'],vals.sum(0)))
    energy=np.nan_to_num(np.linalg.norm(u,axis=2))
    energy[~ok]=0
    # At least two neighbouring points moving together in a grid cell.
    mag=energy.reshape(-1,5,10)
    pair=np.minimum(mag[:,:,:-1],mag[:,:,1:])
    k,y,x=np.unravel_index(pair.argmax(),pair.shape)
    if pair[k,y,x]<.85:
        local='未定位到成片独立位移'
        when=''
    else:
        vec=u[k,y,x:x+2] if u.ndim==4 else u[k,10*y+x:10*y+x+2]
        if np.dot(*vec)<=0:
            direction='分向'
        else:
            direction='向'+name(*vec.mean(0))
        zone=('左' if x<3 else '右' if x>5 else '中')+('上' if y<2 else '下' if y>2 else '部')
        local=f'{zone}{direction} {pair[k,y,x]:.1f}px'
        when=f'{pts[idx[i+k]]:.4f}–{pts[idx[i+k+1]]:.4f}'
    return camera,local,when,count,len(ok),path


def light(y,white,t):
    lo,hi=int(y.argmin()),int(y.argmax())
    if y.max()<23:return '持续近黑'
    if hi and hi<len(y)-1 and y[hi]-max(y[0],y[-1])>29 and (y>y[hi]-14).sum()<=6:
        return f'瞬亮峰 {t[hi]:.3f}s'
    if y.min()<21 and y.max()>42:
        if lo<len(y)*.25:return '从近黑提亮'
        if lo>len(y)*.75:return '压暗到近黑'
        return f'段内落黑 {t[lo]:.3f}s'
    if white.max()>.35:return f'大面积高光 {white.max():.0%}'
    if abs(y[-1]-y[0])>22:return '整体增亮' if y[-1]>y[0] else '整体转暗'
    if y.max()-y.min()>32:return '明暗起伏'
    return '未见强全局明暗变化'
