"""Every coastline on Earth (GSHHG full resolution), and a fast way to draw any spot of it at any scale."""
import numpy as np,math,os
from numba import njit
B='/home/claude/gen/real/bm/x/mpl_toolkits/basemap_data/'
def load():
    if os.path.exists('edges.npz'):
        z=np.load('edges.npz');return {k:z[k] for k in z.files}
    f=open(B+'gshhs_f.dat','rb').read();P=[];off=[0];meta=[]
    for l in open(B+'gshhsmeta_f.dat'):
        q=l.split();t,ar,n,o,k=int(q[0]),float(q[1]),int(q[2]),int(q[5]),int(q[6])
        if t>4 or n<4:continue
        a=np.frombuffer(f,'<f4',k//4,o).reshape(-1,2).astype(np.float64)
        if (a[0]!=a[-1]).any():a=np.vstack([a,a[:1]])
        P.append(a);off.append(off[-1]+len(a));meta.append((t,ar,a[:,0].min(),a[:,1].min(),a[:,0].max(),a[:,1].max()))
    P=np.concatenate(P);off=np.array(off);meta=np.array(meta)
    np.savez('edges.npz',P=P,off=off,meta=meta);return dict(P=P,off=off,meta=meta)
BIN=.05
def index(g):
    P,off,meta=g['P'],g['off'],g['meta'];k=np.ones(len(P),bool);k[off[1:]-1]=False;i=np.nonzero(k)[0];A=P[i];C=P[i+1];E=[np.hstack([A,C])]
    for s in(-360,360):
        m=(np.minimum(A[:,0],C[:,0])+s<181)&(np.maximum(A[:,0],C[:,0])+s>-181);
        # whole rings only, so inside/outside still counts right
        R=np.repeat(np.arange(len(off)-1),np.diff(off))[i];keep=(meta[:,2]+s<181)&(meta[:,4]+s>-181);m=keep[R];E.append(np.hstack([A[m]+[s,0],C[m]+[s,0]]))
    E=np.concatenate(E);E=E[E[:,1]!=E[:,3]];lo=np.floor((np.minimum(E[:,1],E[:,3])+90)/BIN).astype(int);hi=np.floor((np.maximum(E[:,1],E[:,3])+90)/BIN).astype(int);n=hi-lo+1
    r=np.repeat(np.arange(len(E)),n);b=np.repeat(lo,n)+np.arange(len(r))-np.repeat(np.cumsum(n)-n,n);o=np.argsort(b,kind='stable');return E[r[o]].astype(np.float64),np.searchsorted(b[o],np.arange(int(180/BIN)+2))
@njit(cache=True)
def _ras(E,S,x0,y1,dx,dy,w,h,BIN):
    m=np.zeros((h,w),np.uint8);b0=int((y1-h*dy+90)/BIN);b1=int((y1+90)/BIN)
    for b in range(max(b0,0),min(b1,len(S)-2)+1):
        la=b*BIN-90;ra=max(0,int(math.ceil((y1-(la+BIN))/dy-.5)));rb=min(h-1,int(math.floor((y1-la)/dy-.5)))
        for i in range(S[b],S[b+1]):
            xa,ya,xb,yb=E[i]
            if ya>yb:xa,ya,xb,yb=xb,yb,xa,ya
            r0=max(ra,int(math.ceil((y1-yb)/dy-.5))-1);r1=min(rb,int(math.floor((y1-ya)/dy-.5))+1)
            for r in range(r0,r1+1):
                y=y1-(r+.5)*dy
                if not(ya<=y<yb) or not(la<=y<la+BIN):continue
                c=int(math.ceil((xa+(y-ya)*(xb-xa)/(yb-ya)-x0)/dx-.5))
                if c<w:m[r,max(c,0)]^=1
    for r in range(h):
        v=0
        for c in range(w):
            v^=m[r,c];m[r,c]=v
    return m
class World:
    def __init__(s):s.g=load();s.E,s.S=index(s.g)
    def tile(s,lon0,lat1,dlon,dlat,w,h):return _ras(s.E,s.S,lon0,lat1,dlon,dlat,w,h,BIN)
    def around(s,lon,lat,km,n):
        """a square km across, n pixels, middle at lon,lat"""
        r=km/n;dy=r/110.57;dx=r/(111.32*math.cos(math.radians(lat)));return s.tile(lon-dx*n/2,lat+dy*n/2,dx,dy,n,n)
