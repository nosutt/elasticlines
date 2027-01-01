"""Turns a found place into a full map: streets, stations, trains, bridges, tunnels, ferries, helicopters. Same rules as the city maps."""
import sys;sys.path[:0]=['/home/claude/gen/real','/home/claude/gen']
import front,random,time,pickle,cv2,numpy as np,shapely
from front import *
from scan import FW,FH,PX,walk,disk
src=open('/home/claude/gen/real/front.py').read();i=src.index('def make(');j=src.index('def go(');M=src[i:j]
def rep(a,b):
    global M
    assert M.count(a)==1,a;M=M.replace(a,b)
rep("if len(lines)<3 or","if len(lines)<NEED or");rep("want=R.choice([3,3,4])","want=R.choice([NEED,3,4])")
rep("(name=='link' or far(p,10))","(name=='link' or far(p,10) and (D.is_empty or D.distance(e)>7))")
rep("if not br or not tun:","if (not br and not tun) if ONE else (not br or not tun):")
rep("if len(fer)>=3:break","if len(fer)>=(5 if ONE else 3):break");rep("if len(fer)<2:","if len(fer)<(3 if ONE else 2):")
G=front.__dict__;G.update(X0=-18,X1=118,Y0=-8,Y1=224,NEED=3,ONE=False);exec(M,G)
def vec(m,drop=20):
    m=cv2.copyMakeBorder(m*255,8,8,8,8,cv2.BORDER_REPLICATE);m=cv2.GaussianBlur(cv2.resize(m,None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR),(0,0),3);C,H=cv2.findContours((m>127).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);o=[];p=lambda c:(c[:,0,:]/2-8)/PX+np.array([-18,-8])
    for k,c in enumerate(C):
        if H[0][k][3]>=0 or len(c)<8:continue
        hs=[];h=H[0][k][2]
        while h>=0:
            if len(C[h])>8 and shapely.Polygon(p(C[h])).area>drop:hs.append(p(C[h]))
            h=H[0][h][0]
        q=shapely.Polygon(p(c),hs).buffer(0)
        if q.area>drop:o.append(q)
    return unary_union(o).simplify(.12) if o else shapely.Polygon()
def base(r):
    H=np.unpackbits(r['H'])[:FW*FH].reshape(FH,FW);L=np.unpackbits(r['L'])[:FW*FH].reshape(FH,FW);O=((L>0)&(H==0)).astype(np.uint8);c,l=cv2.connectedComponents(L,connectivity=4);mine=(np.isin(l,np.unique(l[H>0]))&(H==0)).astype(np.uint8);K=np.ones((3,3),np.uint8);near=(cv2.dilate(H,K)>0)&(mine>0)
    g=walk(mine,near.astype(np.uint8))/PX if near.any() else np.full(H.shape,1e9);D=vec(((mine>0)&(g<=32)).astype(np.uint8),60) if near.any() else shapely.Polygon();land=vec(L);home=vec(H).intersection(land.buffer(.3));D=D.difference(home.buffer(.05));S=[q for q in geoms(land.difference(home.buffer(.4)).difference(D.buffer(.3))) if q.area>40];fr=box(-26,-16,126,232);sea=fr.difference(land.union(home))
    t,w=0,None;q=home.minimum_rotated_rectangle;e=np.array(q.exterior.coords);k=max(range(4),key=lambda i:np.linalg.norm(e[i+1]-e[i]));v=e[k+1]-e[k];tilt=math.atan2(-v[0],v[1]) if v[1]>=0 else math.atan2(v[0],-v[1])
    # a far end cut off by a pinch is not part of the city: it is where the danger comes through
    HH=sorted(geoms(home),key=lambda q:-q.area);home=HH[0];D=unary_union([D]+[q.buffer(.3) for q in HH[1:] if near.any()]).buffer(.6).intersection(land).difference(home.buffer(.05)) if near.any() else D
    line=home.boundary.intersection(D.buffer(1.2)).difference(sea.buffer(1)) if not D.is_empty else shapely.LineString();c=home.centroid
    return dict(G=land,home=home,H=sorted(geoms(home),key=lambda q:-q.area)[:1],sea=sea,D=D,safe=S,line=line,c=(c.x,c.y),tilt=tilt)
def town(r,secs=9):
    b=base(r);w={};t0=time.time();k=0
    while time.time()-t0<secs:
        k+=1;G['ONE']=len(r['shores'])==1;G['NEED']=1 if G['ONE'] else 2 if r['asp']>=3 or r['arc']<=120 else 3
        try:
            g=G['make'](r['kind'],b,random.Random(k*7919+int(r['lat']*1e4)));g['r']=r;return g
        except No as e:w[str(e)]=w.get(str(e),0)+1
        except Exception as e:w['!'+str(e)[:60]]=w.get('!'+str(e)[:60],0)+1
    return dict(fail=w,r=r)
if __name__=='__main__':
    from multiprocessing import Pool;import collections
    o=pickle.load(open(sys.argv[1],'rb'));random.seed(5);random.shuffle(o);o=o[:int(sys.argv[2])];t=time.time()
    with Pool(int(sys.argv[4]) if len(sys.argv)>4 else 2) as p:T=p.map(town,o,chunksize=1)
    ok=[g for g in T if 'fail' not in g];print(len(ok),'of',len(T),'became full maps',round(time.time()-t),'s')
    c=collections.Counter(max(g['fail'],key=g['fail'].get) for g in T if 'fail' in g);print('stopped by',c);k=collections.Counter(g['r']['kind'] for g in T);y=collections.Counter(g['r']['kind'] for g in ok)
    for a in k:print(' ',a,y[a],'/',k[a])
    pickle.dump(ok,open(sys.argv[3],'wb'))
