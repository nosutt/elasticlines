"""Walks every coast on Earth. Finds land a city could be trapped on, fits it to the game's tall map, and measures the ways out.
Units are the game's: the map is 100 wide and 216 tall. Measured from the three levels that already play well: land 4000-4700, safe shore 7-50 away."""
import sys,time,pickle,math,cv2,numpy as np
from numba import njit
from multiprocessing import Pool
from geo import *
cv2.setNumThreads(1);PX=2;FW,FH=136*PX,232*PX;CX,CY=71*PX,108*PX
DT=lambda m:cv2.distanceTransform(m,cv2.DIST_L2,5)
K3=np.ones((3,3),np.uint8);disk=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
@njit(cache=True)
def walk(M,src):
    """steps over land from where the city is joined on"""
    h,w=M.shape;D=np.full((h,w),1e9,np.float32);q=np.empty((h*w,2),np.int32);a=b=0
    for y in range(h):
        for x in range(w):
            if src[y,x]:D[y,x]=0;q[b]=(y,x);b+=1
    while a<b:
        y,x=q[a];a+=1
        for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
            Y,X=y+dy,x+dx
            if 0<=Y<h and 0<=X<w and M[Y,X] and D[Y,X]>1e8:D[Y,X]=D[y,x]+1;q[b]=(Y,X);b+=1
    return D
@njit(cache=True)
def wet(L,ys,xs,Y,X):
    o=np.zeros(len(ys),np.bool_)
    for i in range(len(ys)):
        n=int(max(abs(Y[i]-ys[i]),abs(X[i]-xs[i])));bad=0
        for k in range(2,n-1):
            if L[int(ys[i]+(Y[i]-ys[i])*k/n+.5),int(xs[i]+(X[i]-xs[i])*k/n+.5)]:bad+=1
        o[i]=bad<=1
    return o
def frame(W,lon,lat,ang,u):
    """the game's map laid over the real place. u: game units in a km, ang: turn"""
    n=int(math.hypot(FW,FH))+8;L=W.around(lon,lat,n/PX/u,n);M=cv2.getRotationMatrix2D((n/2,n/2),ang,1);M[0,2]+=CX-n/2;M[1,2]+=CY-n/2;return L,M,n
def soften(L):
    """a few smooth curves and no specks, the way Mini Motorways draws land"""
    L=(cv2.GaussianBlur(L*255,(0,0),2.1*PX)>127).astype(np.uint8)
    for v in(0,1):
        n,l,s,_=cv2.connectedComponentsWithStats((L==v).astype(np.uint8),connectivity=4)
        for i in range(1,n):
            if s[i,4]<30*PX*PX:L[l==i]=1-v
    return L
def judge(W,lon,lat,ang,u,hm=None,kmpx=None,org=None):
    """hm: the city's land in a tile picture (kmpx km a pixel, middle of the tile at org). None: the island under the middle"""
    L0,M,n=frame(W,lon,lat,ang,u);L=soften(cv2.warpAffine(L0,M,(FW,FH),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE))
    c,l=cv2.connectedComponents(L,connectivity=4)
    if hm is None:
        t=l[CY-60:CY+60,CX-40:CX+40];t=t[t>0]
        if not len(t):return None
        H=(l==np.bincount(t).argmax()).astype(np.uint8)
    else:
        s=1/(PX*u)/kmpx;A=np.array([[s,0,org[0]-s*n/2],[0,s,org[1]-s*n/2]]);I=cv2.invertAffineTransform(M);T=A@np.vstack([I,[0,0,1]]);H=cv2.warpAffine(hm,T,(FW,FH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)
        H=((cv2.GaussianBlur(H*255,(0,0),2.1*PX)>105)&(L>0)).astype(np.uint8);k,q,st,_=cv2.connectedComponentsWithStats(H,connectivity=4)
        if k<2:return None
        H=(q==1+st[1:,4].argmax()).astype(np.uint8)
        # the thin rim of shore left by rounding belongs to the city too
        O=((L>0)&(H==0)).astype(np.uint8);f=O&(1-cv2.dilate(cv2.morphologyEx(O,cv2.MORPH_OPEN,disk(2*PX)),K3));k,q=cv2.connectedComponents(f|H,connectivity=4);H=((q==np.bincount(q[H>0]).argmax())).astype(np.uint8)
    ys,xs=np.nonzero(H)
    if not len(ys) or xs.min()<6 or xs.max()>FW-7 or ys.min()<6 or ys.max()>FH-7:return None
    area=len(ys)/PX**2;tk=2*DT(H).max()/PX;hh=(ys.max()-ys.min())/PX;ww=(xs.max()-xs.min())/PX
    if area<1300 or area>6500 or tk<11:return None
    O=(L>0)&(H==0);O=O.astype(np.uint8);edge=(H>0)&(cv2.erode(H,K3)==0);ring=cv2.dilate(H,K3)>0;join=ring&(O>0);me=np.unique(l[H>0]);mine=(np.isin(l,me)&(H==0)).astype(np.uint8)
    nj,jl,js,_=cv2.connectedComponentsWithStats(cv2.dilate(join.astype(np.uint8),disk(PX*2)),connectivity=8);js=[max(a[2],a[3])/PX-4 for a in js[1:]];js=[a for a in js if a>1.2]
    per=edge.sum()/PX;touch=(edge&(cv2.dilate(O,K3)>0)).sum()/PX;water=1-touch/per
    if water<.60 or len(js)>2:return None
    G=walk(mine,(join&(mine>0)).astype(np.uint8))/PX if js else np.full(H.shape,1e9,np.float32)
    D,lb=cv2.distanceTransformWithLabels(1-H,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);D=D/PX;look=np.zeros((lb.max()+1,2),np.int32);hy,hx=np.nonzero(H);look[lb[hy,hx]]=np.stack([hy,hx],1)
    nO,lO,sO,_=cv2.connectedComponentsWithStats(O,connectivity=4);big=np.zeros(nO,bool)
    for i in range(1,nO):a=sO[i];big[i]=a[4]>140*PX*PX or a[4]>50*PX*PX and(a[0]==0 or a[1]==0 or a[0]+a[2]==FW or a[1]+a[3]==FH)
    far=(G>32)|(mine==0);C=(O>0)&(cv2.erode(O,K3)==0)&big[lO]&(D<46)&(D>2.5)&far;C[:3]=C[-3:]=0;C[:,:3]=C[:,-3:]=0
    y,x=np.nonzero(C)
    if not len(y):return None
    P=look[lb[y,x]];ok=wet(L,y.astype(np.int32),x.astype(np.int32),P[:,0],P[:,1]);y,x,P=y[ok],x[ok],P[ok]
    if len(y)<20*PX:return None
    V=np.zeros(H.shape,np.uint8);V[y,x]=1;k,vl=cv2.connectedComponents(cv2.dilate(V,disk(6*PX)));v=vl[y,x];d=D[y,x];S=[]
    for i in range(1,k):
        q=v==i
        if q.sum()/PX<16:continue
        dv=np.stack([x[q]-P[q,1],y[q]-P[q,0]],1).astype(float);w=1/np.maximum(d[q],4)**2;dv/=np.linalg.norm(dv,axis=1)[:,None]+1e-6;S.append((round(float(d[q].min()),1),round(q.sum()/PX),round(math.degrees(math.atan2((dv[:,1]*w).sum(),(dv[:,0]*w).sum()))),int(np.unique(lO[y[q],x[q]])[0]),dv,w))
    if not S:return None
    # one shore: the same side of the city, or the same land close to the same side
    S.sort(key=lambda s:-s[1]);U=[]
    for t in S:
        for b in U:
            da=abs((t[2]-b[2]+180)%360-180)
            if da<38 or t[3]==b[3] and da<62:b[0]=min(b[0],t[0]);b[1]+=t[1];b[4]=np.concatenate([b[4],t[4]]);b[5]=np.concatenate([b[5],t[5]]);break
        else:U.append(list(t))
    S=U
    T=np.concatenate([s[4] for s in S]);a=np.degrees(np.arctan2(T[:,1],T[:,0]))%360;hs=np.histogram(a,24,(0,360))[0]>3*PX;gap=best=0
    for t in range(48):
        gap=0 if hs[t%24] else gap+1;best=max(best,gap)
    arc=360-15*min(best,24);B=np.ones(H.shape,np.uint8);B[y,x]=0;hug=float((edge&(DT(B)/PX<22)).sum()/PX/(per*water));asp=hh/max(area/hh,1);near=min(s[0] for s in S);own={s[3] for s in S}
    jy,jx=np.nonzero(join);return dict(lon=lon,lat=lat,ang=ang,u=u,H=np.packbits(H),L=np.packbits(L),area=round(area),thick=round(tk,1),asp=round(asp,1),water=round(water,2),joins=[round(a,1) for a in js],shores=[tuple(s[:3]) for s in S],lands=len(own),arc=arc,hug=round(hug,2),near=near)
def kind(r):
    j=len(r['joins']);a=r['asp'];n=len(r['shores'])
    if r['arc']>=200 and r['hug']>=.55 and j:return 'fjord land'
    if j==2:return 'isthmus or strip'
    if j==1:return 'spit' if a>=3.6 else 'peninsula'
    if a>=3.4 and r['arc']<=190:return 'barrier island'
    if r['arc']>=230:return 'island in a river or sound'
    return 'coast island'
def fit(w,h,area):
    """size and turn: long side up the phone"""
    if h/w>3:return min(64/w,165/h,math.sqrt(4300/area))
    return min(68/w,116/h,math.sqrt(4700/area))
def lay(m,res):
    """middle, turn and scale for a piece of land in a picture"""
    y,x=np.nonzero(m);(cx,cy),(w,h),a=cv2.minAreaRect(np.stack([x,y],1).astype(np.float32));w+=1;h+=1
    if w>h:w,h,a=h,w,a+90
    a=(a+90)%180-90;return cx,cy,a,fit(w*res,h*res,len(y)*res*res),w,h
def islands(a):
    o=[]
    for lon,lat,ar in a:
        km=math.sqrt(ar)*2.2
        for _ in range(4):
            n=300;L=WD.around(lon,lat,km,n);k,l,s,c=cv2.connectedComponentsWithStats(L,connectivity=4);i=l[n//2,n//2]
            if not i:
                q=l[n//2-30:n//2+30,n//2-30:n//2+30];q=q[q>0]
                if not len(q):i=0;break
                i=np.bincount(q).argmax()
            b=s[i]
            if b[0]==0 or b[1]==0 or b[0]+b[2]==n or b[1]+b[3]==n:km*=1.7;continue
            break
        else:continue
        if not i:continue
        res=km/n;cx,cy,g,u,w,h=lay(l==i,res)
        if h/w>13:continue
        lo=lon+(cx-n/2)*res/(111.32*math.cos(math.radians(lat)));la=lat-(cy-n/2)*res/110.57;r=judge(WD,lo,la,g,u)
        if r:r['km']=round(float(h*res),1);r['r']=0;r['kind']=kind(r);o.append(r)
    return o
CORE,MG=880,230;N=CORE+2*MG
def tile(a):
    """land that sticks out: what is left when a wide brush can't reach into it"""
    r,lo,la=a;res=r/6;R=6.;dy=res/110.57;dx=res/(111.32*math.cos(math.radians(la)));L=WD.tile(lo-dx*N/2,la+dy*N/2,dx,dy,N,N);o=[]
    if L.all() or not L.any():return o
    core=(DT(np.pad(L,1,mode='edge'))[1:-1,1:-1]>R).astype(np.uint8);D2=DT(1-core) if core.any() else np.full(L.shape,99.,np.float32);op=(D2<=R*1.05);Z=((L>0)&(D2>R*1.14)).astype(np.uint8);k,l,s,c=cv2.connectedComponentsWithStats(Z,connectivity=4)
    for i in range(1,k):
        b=s[i]
        if b[4]<5*R*R or b[0]==0 or b[1]==0 or b[0]+b[2]==N or b[1]+b[3]==N:continue
        p=8;x0,y0,x1,y1=max(b[0]-p,0),max(b[1]-p,0),min(b[0]+b[2]+p,N),min(b[1]+b[3]+p,N);m=(l[y0:y1,x0:x1]==i);d=D2[y0:y1,x0:x1]
        if d[m].max()<R*2.6:continue
        g=m.astype(np.uint8);free=((L[y0:y1,x0:x1]>0)&~op[y0:y1,x0:x1]).astype(np.uint8)
        for _ in range(3):g=cv2.dilate(g,K3)&free
        A=int(g.sum());th=2*DT(np.pad(g,1))[1:-1,1:-1].max();ln=A/max(th*.8,1);q=max(1,round(ln/(th*9))) if ln>th*12 else 1;G=[g]
        if q>1:
            yy,xx=np.nonzero(g);cv2.setRNGSeed(1);_,lab,_=cv2.kmeans(np.stack([xx,yy],1).astype(np.float32),min(q,40),None,(3,15,.5),1,cv2.KMEANS_PP_CENTERS);G=[]
            for t in range(min(q,40)):f=np.zeros_like(g);e=lab[:,0]==t;f[yy[e],xx[e]]=1;G.append(f)
        elif not (cv2.dilate(g,K3)&(1-free)&L[y0:y1,x0:x1]).any():continue   # a whole island, done already
        for f in G:
            if f.sum()<4*R*R:continue
            cx,cy,ag,u,w,h=lay(f,res);X,Y=cx+x0,cy+y0
            if not(MG<=X<MG+CORE and MG<=Y<MG+CORE):continue
            lon=lo+(X-N/2)*dx;lat=la-(Y-N/2)*dy;v=judge(WD,lon,lat,ag,u,f,res,(cx,cy))
            if v:v['km']=round(float(h*res),1);v['r']=r;v['kind']=kind(v);o.append(v)
    return o
RS=(.3,.6,1.2,2.4,4.8,9.6)
def tiles(r,W,box=None):
    res=r/6;dy=CORE*res/110.57;o=[];E=W.E;mx=(E[:,0]+E[:,2])/2;my=(E[:,1]+E[:,3])/2;row=np.floor((my+60)/dy).astype(int);k=(my>-60)&(my<83)&(mx>=-180)&(mx<180)
    la=-60+(row+.5)*dy;dx=CORE*res/(111.32*np.cos(np.radians(la)));col=np.floor((mx+180)/dx).astype(int);q=np.unique(np.stack([row[k],col[k]],1),axis=0);la=-60+(q[:,0]+.5)*dy;lo=-180+(q[:,1]+.5)*CORE*res/(111.32*np.cos(np.radians(la)));o=[(r,a,b) for a,b in zip(lo,la)]
    return [t for t in o if not box or box[0]<t[1]<box[2] and box[1]<t[2]<box[3]]
WD=World()
def isl(W,box=None):
    m=W.g['meta'];off=W.g['off'];P=W.g['P'];i=np.nonzero(np.isin(m[:,0],(1,3))&(m[:,1]>.7)&(m[:,1]<9000)&(m[:,3]>-60)&(m[:,5]<83))[0];o=[]
    for j in i:
        q=P[off[j]:off[j+1]-1]
        if len(q)<14:continue
        lo,la=(q.min(0)+q.max(0))/2;lo=(lo+180)%360-180
        if not box or box[0]<lo<box[2] and box[1]<la<box[3]:o.append((lo,la,m[j,1]))
    return o
if __name__=='__main__':
    box=tuple(map(float,sys.argv[2].split(','))) if len(sys.argv)>2 else None;I=isl(WD,box);T=[t for r in RS for t in tiles(r,WD,box)];print(len(I),'islands,',len(T),'stretches of coast to check',flush=True);t0=time.time();out=[]
    with Pool(2) as p:
        for k,x in enumerate(p.imap_unordered(islands,[I[i:i+40] for i in range(0,len(I),40)])):out+=x
        print('islands',len(out),round(time.time()-t0),'s',flush=True)
        for k,x in enumerate(p.imap_unordered(tile,T,chunksize=8)):
            out+=x
            if k%4000==3999:print(k+1,'of',len(T),len(out),round(time.time()-t0),'s',flush=True)
    pickle.dump(out,open(sys.argv[1],'wb'));print('found',len(out),round(time.time()-t0),'s')
