"""The opening: a whole world of coastlines, and for each place closer and closer pictures of its real shores. python3 globe.py world | day | hook"""
import sys,json,math,pickle,os,cv2,numpy as np
from geo import World
R=6371.0088;Q=512;OUT='/home/claude/elasticlines/island/daily/'
def sdf(m,px,width,out):
    """distance to the shore, land above the middle. 4 grey steps a pixel"""
    a=cv2.distanceTransform(m,cv2.DIST_L2,5)-cv2.distanceTransform(1-m,cv2.DIST_L2,5);a=cv2.GaussianBlur(a,(0,0),m.shape[1]/width*.6);d=cv2.resize(a,(width,out),interpolation=cv2.INTER_AREA)*width/m.shape[1];return np.clip(127.5+d*4,0,255).astype(np.uint8)
def clean(m,land,lake):
    for v,a in((1,land),(0,lake)):   # drop specks, the way the map does
        k,l,s,_=cv2.connectedComponentsWithStats((m==v).astype(np.uint8),connectivity=4);bad=s[:,4]<a;bad[0]=False;m[bad[l]]=1-v
def hudson():
    """the coast data stops the Hudson at Midtown. Its course above that, from the river data, with its real widths in km"""
    from geo import B;f=open(B+'rivers_f.dat','rb').read();P=[]
    for l in open(B+'riversmeta_f.dat'):
        q=l.split();a=np.frombuffer(f,'<f4',int(q[6])//4,int(q[5])).reshape(-1,2).astype(float)
        if len(a) in(192,133) and abs(a[0,0]%360-286.38)<.01 or len(a)==133 and abs(a[0,1]-42)<.01 and abs(a[0,0]%360-286.053)<.01:P.append(np.c_[(a[:,0]+180)%360-180,a[:,1]])
    P.sort(key=lambda a:-a[0,1]);assert len(P)==2,len(P);S=np.array([(-73.965,41.25),(-73.925,41.20),(-73.90,41.16),(-73.885,41.10),(-73.885,41.05),(-73.893,41.0),(-73.908,40.95),(-73.922,40.90),(-73.953,40.85),(-73.968,40.82),(-73.987,40.79),(-74.006,40.765),(-74.016,40.745)])
    c=np.concatenate([P[0],P[1],S]);w=np.interp(c[:,1],[40.7,40.97,41.03,41.07,41.17,41.21,41.26,41.3,41.42,41.5,41.56,42,42.6,43],[1.25,1.3,2.0,3.6,3.6,4.2,1.9,.7,.7,1.9,1.2,1.0,.6,.3]);return c,w
HUD=hudson()
_G=None
def glob(W):
    global _G
    if _G is None:
        n=16384;_G=W.tile(-180,90,360/n,180/(n//2),n,n//2)
        # Antarctica is kept apart in the data
        from geo import B;f=open(B+'gshhs_f.dat','rb').read()
        for l in open(B+'gshhsmeta_f.dat'):
            q=l.split()
            if q[0]!='5':continue
            a=np.frombuffer(f,'<f4',int(q[6])//4,int(q[5])).reshape(-1,2).astype(float)
            for o in(-360,0,360):cv2.fillPoly(_G,[np.round(np.stack([(a[:,0]+o+180)*n/360,(90-a[:,1])*n/360],1)).astype(np.int32)],1)
        c,w=HUD;u=[((c[i,0]+180)*n/360,(90-c[i,1])*n/360) for i in range(len(c))]
        for i in range(len(u)-1):
            if w[i]>1.4 or c[i,1]<41:cv2.line(_G,tuple(int(round(x)) for x in u[i]),tuple(int(round(x)) for x in u[i+1]),0,1)
    return _G
def near(W,lat,lon,wide):
    """the land in a square wide km across, seen from straight above lat,lon: the same view the globe has"""
    n=1024;g=(np.arange(n)+.5)/n*wide-wide/2;X,Y=np.meshgrid(g/R,-g/R);r2=X*X+Y*Y;ok=r2<.98;z=np.sqrt(np.maximum(1-r2,0));la,lo=math.radians(lat),math.radians(lon)
    P=np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)]);E=np.array([-math.sin(lo),math.cos(lo),0]);N=np.cross(P,E);p=X[...,None]*E+Y[...,None]*N+z[...,None]*P;LA=np.degrees(np.arcsin(np.clip(p[...,2],-1,1)));LO=(np.degrees(np.arctan2(p[...,1],p[...,0]))-lon+180)%360-180
    a0,a1,o0,o1=LA[ok].min(),LA[ok].max(),LO[ok].min(),LO[ok].max()
    if wide>900 or o1-o0>60:
        G=glob(W);h,w=G.shape;m=cv2.remap(G*255,(((LO+lon+180)%360)/360*w-.5).astype(np.float32),((90-LA)/180*h-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    else:
        dy=(a1-a0)/1500;dx=(o1-o0)/1500;t=W.tile(lon+o0-dx*4,a1+dy*4,dx,dy,1508,1508);m=cv2.remap(t*255,((LO-o0)/dx+3.5).astype(np.float32),((a1-LA)/dy+3.5).astype(np.float32),cv2.INTER_LINEAR)
    if abs(lat-41.5)<8 and abs(lon+73.9)<12:
        c,w=HUD;a,o=np.radians(c[:,1]),np.radians(c[:,0]);p3=np.stack([np.cos(a)*np.cos(o),np.cos(a)*np.sin(o),np.sin(a)],1);u=np.stack([(p3@E*R/wide+.5)*n,(.5-p3@N*R/wide)*n],1)
        for i in range(len(u)-1):
            t=w[i]*n/wide
            if (t>.5 or wide<900) and np.abs(u[i]-n/2).max()<4*n:cv2.line(m,tuple(int(round(x*16)) for x in u[i]),tuple(int(round(x*16)) for x in u[i+1]),0,max(2 if wide<900 else 1,int(round(t))),cv2.LINE_8,4)
    b=.10/(wide/n)   # the data's own little stair-steps, smoothed away up close
    if b>1:m=cv2.GaussianBlur(m,(0,0),b)
    m=(m>127).astype(np.uint8);m[~ok]=0
    clean(m,14,20);return sdf(m,n,Q,Q)
def zoom(W,lat,lon,view,name):
    w=[view*1.7,view*8.5,view*42,min(view*210,7000)];w=[min(x,7000) for x in w];A=[near(W,lat,lon,x) for x in w];cv2.imwrite(OUT+name+'.webp',cv2.vconcat([cv2.hconcat(A[:2]),cv2.hconcat(A[2:])]),[cv2.IMWRITE_WEBP_QUALITY,88]);return [round(x,3) for x in w]
if __name__=='__main__':
    W=World();os.makedirs(OUT,exist_ok=True)
    if 'world' in sys.argv:
        print('Antarctica',[int(W.tile(x,-79.9,.1,.1,2,2)[0,0]) for x in(0,90,-120)],'S Pole',int(W.tile(10,-89.5,.1,.1,2,2)[0,0]));G=glob(W);g=(cv2.resize(G*255,(8192,4096),interpolation=cv2.INTER_AREA)>127).astype(np.uint8);clean(g,5,26);S=sdf(g,0,2048,1024);cv2.imwrite(OUT+'world.webp',S,[cv2.IMWRITE_WEBP_QUALITY,90]);cv2.imwrite('/tmp/world.png',S);print(os.path.getsize(OUT+'world.webp'))

    def km(u,ang,T):
        """from the game's own units to km east and south of the place"""
        c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang));R1=np.array([[c,s],[-s,c]]);S=np.diag([T[0],T[3]]);M=R1.T@np.linalg.inv(S)/u;o=S@np.array([53,100])+np.array(T[4:6]);return M,o
    if 'day' in sys.argv:
        import daily;K=pickle.load(open('keep.pkl','rb'));D=json.loads(open(OUT+'days.js').read().split('=',1)[1].rstrip(';\n'))['maps']
        for k in D:
            f=OUT+k+'.js';t=open(f).read();i=len('window.DAILY=');d,n=json.JSONDecoder().raw_decode(t[i:]);r=next(r for r in K if round(r['lat'],3)==d['lat'] and round(r['lon'],3)==d['lon']);p=daily.prepare(r);M,o=km(r['u'],r['ang'],p['T']);v=200*math.sqrt(abs(np.linalg.det(M)))
            d['level']['globe']=dict(lat=r['lat'],lon=r['lon'],M=[round(float(x),6) for x in M.ravel()],o=[round(float(x),3) for x in o],w=zoom(W,r['lat'],r['lon'],v,k),img='daily/'+k+'.webp');open(f,'w').write(t[:i]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+t[i+n:]);print(k,round(v,1),'km',os.path.getsize(OUT+k+'.webp'))
    if 'hook' in sys.argv:
        # the same turn and size as levels/hook.py
        S=15.4;T=math.radians(207);c,s=math.cos(T),math.sin(T);O=((740-500)*.017,(655-500)*.017);A=S*np.array([[c,-s],[s,c]]);off=np.array([50,38])-A@np.array(O);A=-A;off=np.array([100,200])-off;M=np.linalg.inv(A);la,lo=40.452,-74.0;q=np.array([(lo+74.03)*111.32*math.cos(math.radians(40.435)),-(la-40.435)*110.57]);o=A@q+off;v=200*math.sqrt(abs(np.linalg.det(M)))
        print(json.dumps(dict(lat=la,lon=lo,M=[round(float(x),6) for x in M.ravel()],o=[round(float(x),3) for x in o],w=zoom(W,la,lo,v,'sandyhook'),img='daily/sandyhook.webp')))
