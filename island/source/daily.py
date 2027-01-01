"""One real place a day, made into a playable level. python3 daily.py make DATE... """
import sys,os,math,json,random,pickle,cv2,numpy as np,shapely,shapely.affinity as AF
sys.path[:0]=['/home/claude/world','/home/claude/levels','/home/claude/gen/real','/home/claude/gen']
os.chdir('/home/claude/levels');import maps;maps_src=open('maps.py').read();os.chdir('/home/claude/world')
import front
from build import *
import build as _b; BD=sys.modules["build"]
from scan import soften,walk,WD,PX
from shapely.geometry import Point,LineString,Polygon,box
from shapely.ops import unary_union
import reverse_geocoder as rg,geonamescache
CN=geonamescache.GeonamesCache().get_countries()
OX,OY,BW,BH=-150,-230,400,570
M2=BD.M
def R2(a,b):
    global M2;assert M2.count(a)==1,a;M2=M2.replace(a,b)
R2("len(fer)>=(5 if ONE else 3)","len(fer)>=FER");R2("for _ in range(1500):","for _ in range(5000):");R2("len(fer)<(3 if ONE else 2)","len(fer)<3")
# his rule: 3 ferries, 1 train line, 2 bridges. The one line should reach as much of the city as it can
R2("want=R.choice([NEED,3,4])","want=1");R2("if len(lines)>=want and len(seen)>=len(ST)*.75 or len(lines)>=4:break","if len(lines)>=1:break")
R2("if len(lines)<NEED or len(seen)<len(ST)*.7:","if len(lines)<1 or len(seen)<4:")
R2("br=cross(R.choice([1,2]),3,48,'bridge',safe,14);tun=cross(1,5,60,'tunnel',safe,12)","br=cross(2,3,50,'bridge',safe,16);tun=[]");R2("if (not br and not tun) if ONE else (not br or not tun):","if len(br)<2:")
R2("if M1.contains(e) and","if M1.contains(e) and (e.x<X0-2 or e.x>X1+2) and abs(l.coords[1][1]-l.coords[0][1])<60 and")
def rast(polys):
    m=np.zeros((BH*PX,BW*PX),np.uint8);t=lambda c:np.round((np.asarray(c)[:,:2]-[OX,OY])*PX*16).astype(np.int32)
    for q in polys:cv2.fillPoly(m,[t(q.exterior.coords)]+[t(i.coords) for i in q.interiors],1,shift=4)
    return m
def big_vec(m,drop):
    h,w=m.shape;m=cv2.GaussianBlur(cv2.resize(m*255,None,fx=2,fy=2),(0,0),3);C,H=cv2.findContours((m>127).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);o=[];p=lambda c:c[:,0,:]/2/PX+[OX,OY]
    for k,c in enumerate(C):
        if H[0][k][3]>=0 or len(c)<8:continue
        hs=[];i=H[0][k][2]
        while i>=0:
            if len(C[i])>8 and Polygon(p(C[i])).area>drop:hs.append(p(C[i]))
            i=H[0][i][0]
        q=Polygon(p(c),hs).buffer(0)
        o+=[z for z in geoms(q) if z.area>drop]
    return o
def prepare(r):
    H=np.unpackbits(r['H'])[:FW*FH].reshape(FH,FW);home=max(geoms(BD.vec(H)),key=lambda q:q.area)
    def land(flip):
        n=int(math.hypot(BW,BH)*PX)+8;L=WD.around(r['lon'],r['lat'],n/PX/r['u'],n);A=cv2.getRotationMatrix2D((n/2,n/2),r['ang']+(180 if flip else 0),1);A[0,2]+=(53-OX)*PX-n/2;A[1,2]+=(100-OY)*PX-n/2
        return soften(cv2.warpAffine(L,A,(BW*PX,BH*PX),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE))
    K=np.ones((3,3),np.uint8);south=None;h=home;L=land(False);Hm=rast([h])&L;c,l=cv2.connectedComponents(L,connectivity=4);ids=np.unique(l[Hm>0]);ids=ids[ids>0];mine=(np.isin(l,ids)&(Hm==0)).astype(np.uint8)
    O=mine&(1-cv2.dilate(cv2.morphologyEx(mine,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),K));Hm|=O&cv2.dilate(Hm,np.ones((9,9),np.uint8));mine&=1-Hm;near=(cv2.dilate(Hm,K)>0)&(mine>0);g=walk(mine,near.astype(np.uint8))/PX if near.sum()>6 else np.full(Hm.shape,1e9);Dm=((mine>0)&(g<=34)).astype(np.uint8)
    if Dm.sum()>=200:south=bool(np.nonzero(near)[0].mean()/PX+OY>h.centroid.y)
    else:south=random.Random(int(abs(r['lon'])*1e4)).random()<.5
    P=big_vec(L,70);hp=unary_union(big_vec(Hm,200)).buffer(.5);tot=unary_union(P);home=max(geoms(hp.intersection(tot)),key=lambda q:q.area);D=unary_union(big_vec(Dm,60)).buffer(.7).intersection(tot).difference(home) if Dm.sum()>=200 else Polygon()
    a,b,c,d=home.bounds;sy=min(1,126/(d-b));sx=min(max(3500/(home.area*sy),.85),1.45,70/(c-a),sy*1.65);T=[sx,0,0,sy,52-sx*(a+c)/2,max(38,97-sy*(d-b)/2)-sy*b];f=lambda g:AF.affine_transform(g,T)
    home=f(home).buffer(-.8).buffer(1.6).buffer(-.8);home=max(geoms(home),key=lambda q:q.area);tot=f(tot).union(home);D=unary_union([z for z in geoms(f(D).difference(home)) if z.area>25]);S=[q for q in geoms(tot.difference(home.union(D))) if q.area>60]
    return dict(home=home,D=D,safe=S,tot=tot,sx=sx/sy,south=south,T=[float(x) for x in T])
COL=[('Red','#C81E35'),('Blue','#1D56A5'),('Yellow','#DDA71A'),('Green','#0C8A4C')]
def level(r,secs=14):
    import time
    p=prepare(r);home,D,S=p['home'],p['D'],p['safe']
    if home.area<1900 or not S:return 'small'
    G=front.__dict__;one=0;G.update(X0=-4,X1=104,Y0=22,Y1=200,ONE=one,FER=3,NEED=1 if one else 2);exec(M2,G)
    fr=box(-26,-16,130,232);sea=fr.difference(unary_union([home,D]+S));q=home.minimum_rotated_rectangle;e=np.array(q.exterior.coords);k=max(range(4),key=lambda i:np.linalg.norm(e[i+1]-e[i]));v=e[k+1]-e[k];tilt=math.atan2(-v[0],v[1]) if v[1]>=0 else math.atan2(v[0],-v[1])
    b=dict(G=p['tot'],home=home,H=[home],sea=sea,D=D,safe=[z for q in S for z in geoms(q.intersection(fr)) if z.area>40],line=home.boundary.intersection(D.buffer(1.2)).difference(sea.buffer(1)) if not D.is_empty else LineString(),c=None,tilt=tilt);t0=time.time();k=0;w={}
    while time.time()-t0<secs:
        k+=1
        try:
            g=G['make']('x',b,random.Random(k*7919+int(r['lat']*1e4)));m=export(r,p,g,tilt)
            return m
        except Exception as x:w[str(x)[:40]]=w.get(str(x)[:40],0)+1
    return w
ms=maps_src[maps_src.index('def make('):maps_src.index('RED,BLU')]
def R3(a,b):
    global ms;assert ms.count(a)==1,a;ms=ms.replace(a,b)
R3("D=dict(land=[pl(isles[0][0],1),pl(west),pl(east)]+[pl(i,1) for i,_ in isles[1:]]","D=dict(land=LAND(pl)")
R3(";assert (west if b[0]<50 else east).contains(Point(b)),n","");i=ms.index("js=json.dumps(D");ms=ms[:i]+"return D\n"
exec(ms.replace('def make(','def dmake('),maps.__dict__)
rim=lambda T:[dict(p=np.round(np.array(c.coords)[:-1],2).tolist(),h=h) for q in geoms(T) if q.area>60 for h,c in [(0,q.exterior)]+[(1,i) for i in q.interiors]]
def hop(p,g):
    """his rule: a small island that a bridge reaches is part of the city, and gets its own bridge on to the far shore"""
    home,D,S=p['home'],p['D'],p['safe'];fr=box(-26,-16,130,232);U=g['bridges'];T=[l['p'] for l in g['lines']];end=lambda u:Point(u['l'].coords[1]);I=[]
    for u in U:
        q=min(S,key=lambda z:z.distance(end(u)))
        if 150<q.area<1000 and fr.contains(q) and not any(q is z for z in I):I.append(q)
    S=[q for q in S if not any(q is z for z in I)];got=[];out=[];fly=lambda c:[LineString(c[1:3])]
    for q in I:
        mine=[u for u in U if q.distance(end(u))<1];C=[];wet=fr.difference(unary_union([home,D]+I+S))
        for t in np.arange(0,q.exterior.length,1.2):
            a=q.exterior.interpolate(t)
            for m in S:
                if m.area<400:continue
                for b in [m.exterior.interpolate(m.exterior.project(a))]+[Point(a.x+72*math.cos(w),a.y+72*math.sin(w)) for w in np.linspace(0,6.283,36,endpoint=False)]:
                    l=LineString([a,b])
                    if not l.intersects(m):continue
                    k=l.intersection(m.exterior);k=min((z for z in getattr(k,'geoms',[k]) if z.geom_type=='Point'),key=a.distance,default=None)
                    if k is None:continue
                    l=LineString([a,k]);n=l.length
                    far=not(n<46 and -6<k.x<106 and 18<k.y<204)
                    if not 4<n<68 or not -12<k.x<116 or not -14<k.y<210 or l.intersection(wet).length<n-1.2 or min(l.distance(z) for z in T)<4 or min(l.distance(u['l']) for u in U+out)<9 or not D.is_empty and D.distance(k)<9:continue
                    C.append((n-.35*min(a.distance(end(u)) for u in mine)+60*far,l))
        C.sort(key=lambda z:z[0]);new=[]
        for _,l in C:
            if len(new)==len(mine):break
            if all(l.distance(z['l'])>14 for z in new):new.append(dict(k='bridge',l=l))
        if not new:raise Exception('an island with no way on')
        got.append((q,mine));out+=new
    return got,out
def export(r,p,g,tilt,twin=None):
    home,D,S=p['home'],p['D'],p['safe'];got,more=twin['got'] if twin else hop(p,g);isle=[q for q,_ in got];S=[q for q in S if not any(q is z for z in isle)];city=unary_union([home]+isle);over=[u for _,m in got for u in m];rng=random.Random(9);c=home.centroid;d=(-math.sin(tilt),math.cos(tilt));n=(d[1],-d[0]);L=[]
    for k in range(-14,15):
        u=k*8.1+rng.uniform(-.6,.6);L.append(LineString([(c.x+n[0]*u+d[0]*v+.5*math.sin(v*.06+k),c.y+n[1]*u+d[1]*v) for v in np.arange(-120,121,3)]));v=k*7.0+rng.uniform(-.6,.6);L.append(LineString([(c.x+d[0]*v+n[0]*q,c.y+d[1]*v+n[1]*q) for q in(-110,110)]))
    ST={f'S{i}':(round(q.x,2),round(q.y,2)) for i,q,_ in g['ST']};use={};LN=[];keep=set(i for l in g['lines'] for i in l['s']);ST={k:v for k,v in ST.items() if int(k[1:]) in keep}
    for (nm,col),l in zip(COL,g['lines']):
        a=l['a'];s=[ST[f'S{i}'] for i in l['s']];X=140 if a[0]>50 else -40;dx=X-a[0];sl=(a[1]-s[0][1])/((a[0]-s[0][0]) or 1);P=[(X,a[1]+max(-25,min(25,sl*dx*.5))),tuple(a)]
        pts=[a]+s+[s[-1]]
        for j,i in enumerate(l['s']):
            t=np.subtract(pts[j+2],pts[j]);t=t/(np.linalg.norm(t) or 1);o=use.get(i,0);use[i]=o+1;tot=sum(i in z['s'] for z in g['lines']);w=(o-(tot-1)/2)*1.8;P.append((f'S{i}',round(-t[1]*w if abs(t[1])>=abs(t[0]) else 0,2),round(w if abs(t[1])<abs(t[0]) else 0,2)))
        LN.append((nm,col,P))
    cr=[];seen=set()
    for u in [u for u in g['bridges'] if not any(u is z for z in over)]+more+g['tunnels']:
        a,b=map(np.array,u['l'].coords);v=(b-a)/np.linalg.norm(b-a);e=b+v*5;w='Tunnel' if u['k']=='tunnel' else 'Bridge';nm=('Long ' if u['l'].length>24 else 'Short ')+w
        if nm in seen:nm=('Old ' if 'Old '+w not in seen else 'New ')+w
        seen.add(nm);cr.append((nm,4 if w=='Tunnel' else 3,tuple(a),tuple(e)))
    y0,y1=home.bounds[1],home.bounds[3];spot=lambda f:(lambda q:(q.x,q.y))(max(geoms(home.intersection(box(-99,y0+(y1-y0)*f-4,199,y0+(y1-y0)*f+4))),key=lambda q:q.area).representative_point())
    tot=p['tot'];LAND=lambda pl:[pl(home,1)]+[pl(q,1) for q in isle]+[pl(q.simplify(.1),1) for q in geoms(D.buffer(.12).intersection(tot))]+[pl(q.simplify(.1)) for z in S for q in geoms(z.buffer(.12).intersection(tot)) if q.area>50]+[pl(Polygon([(x,y),(x+9,y),(x+9,y+9),(x,y+9)])) for x,y in((-600,700),(600,-500))]
    maps.LAND=LAND;LK=[('Island Bridge'if i==0 else 'Little Bridge',tuple(u['l'].coords[0]),tuple(u['l'].coords[1])) for i,u in enumerate(over)];IS=[(home,L)]
    for q in isle:
        w=random.Random(3);z=q.minimum_rotated_rectangle;e=np.array(z.exterior.coords);v=e[1]-e[0] if np.linalg.norm(e[1]-e[0])>np.linalg.norm(e[2]-e[1]) else e[2]-e[1];v=v/np.linalg.norm(v);n2=np.array([-v[1],v[0]]);c0=np.array(q.centroid.coords[0]);IS.append((q,[LineString([c0+v*(k*7.4+w.uniform(-.5,.5))+n2*t for t in(-90,90)]) for k in range(-9,10)]+[LineString([c0+n2*(k*7.2+w.uniform(-.5,.5))+v*t for t in(-90,90)]) for k in range(-9,10)]))
    M=maps.dmake('x',IS,None and 0 or Polygon([(900,900),(901,900),(901,901)]),Polygon([(900,900),(901,900),(901,901)]),cr,LK,ST,LN,[('hospital',spot(.45)),('school',spot(.25)),('church',spot(.7)),('school',spot(.85))]+(twin['kinds'] if twin else []),[spot(.1),spot(.58)]+(twin['parks'] if twin else []),seed=5)
    M['shore']=rim(tot.simplify(.08));M['land']=[dict(l,p=np.round(l['p'],2).tolist()) for l in M['land']]
    if len(M['blocks'])<26:raise Exception('few blocks')
    craft=[['boat',[round(x,1) for x in f['l'].coords[0]],[round(x,1) for x in f['l'].coords[1]],round(.13+.37*i%1,2)] for i,f in enumerate(g['ferries'])]+[['heli',[round(c['q'].x,1),round(c['q'].y,1)],[round(c['n'].x,1),round(c['n'].y,1)],.4+.3*i] for i,c in enumerate(g['choppers'])]
    safe=[q for q in S if q.area>300];wet=box(-26,-16,130,232).difference(unary_union([city,D]+p['safe']));roads=[LineString([a,b]) for _,_,a,b in cr]+[LineString(k[1:]) for k in LK]
    for c in craft:
        if not isle or min(q.distance(Point(c[2])) for q in isle)>1:continue
        a=Point(c[1]);B=[]
        others=[LineString(z[1:3]) for z in craft if z is not c]
        for q in safe:
            pts=[q.exterior.interpolate(t) for t in np.arange(0,q.exterior.length,2)] if c[0]=='boat' else [Point(a.x+u*math.cos(w),a.y+u*math.sin(w)) for u in range(26,80,6) for w in np.linspace(0,6.28,30)]
            for b in pts:
                l=LineString([a,b])
                if not -2<b.x<102 or not 26<b.y<196 or l.length<8 or c[0]=='heli' and not q.buffer(-4).contains(b) or c[0]=='boat' and l.intersection(wet).length<l.length-1.5:continue
                if min(l.distance(z) for z in roads)<3 and c[0]=='boat' or min(b.distance(Point(z.coords[1])) for z in others)<9:continue
                B.append((l.length+25*sum(l.crosses(z) for z in others),b))
        if not B:raise Exception('a boat has nowhere to land')
        b=min(B,key=lambda z:z[0])[1];c[2]=[round(b.x,1),round(b.y,1)]
    if len(cr)<2:raise Exception('needs two bridges out')
    w=rg.search([(r['lat'],r['lon'])],mode=1)[0];ctry=CN.get(w['cc'],{}).get('name',w['cc']);st=w['admin1'] if w['cc'] in('US','CA','AU','GB') and w['admin1'] else ctry;km=math.hypot((float(w['lat'])-r['lat'])*110.6,(float(w['lon'])-r['lon'])*111.3*math.cos(math.radians(r['lat'])))
    return dict(map=M,craft=craft,home=[round(x,1) for x in home.bounds],near=[w['name'],st,ctry,round(km)],n=dict(g['n'],ferries=len(g['ferries'])),lat=round(r['lat'],3),lon=round(r['lon'],3),kind=r['kind'],shores=len(r['shores']),km=r['km'],stretch=round(p['sx'],2),isles=[[round(x,1) for x in unary_union([q]+[u['l'] for u in more]).bounds] for q in isle],out=len(cr),join=not D.is_empty,south=p['south'])
if __name__=='__main__':
    K=pickle.load(open('keep.pkl','rb'));random.seed(int(sys.argv[1]));N=int(sys.argv[2]);by={}
    for r in K:
        if r['km']>=2.6 and abs(r['lat'])<72 and abs(r['ang'])<=30:by.setdefault(r['kind'],[]).append(r)
    from multiprocessing import Pool
    kinds=['barrier island','peninsula','island in a river or sound','spit','fjord land','coast island','isthmus or strip'];J=[random.choice(by[kinds[i%7]]) for i in range(N)]
    with Pool(2) as p:o=p.map(level,J,chunksize=1)
    ok=[m for m in o if isinstance(m,dict) and 'map' in m];print(len(ok),'of',N)
    for m,r in zip(o,J):print(r['kind'],'|',(m['near'],m['n'],'blocks',len(m['map']['blocks']),'kb',len(json.dumps(m))//1024,'stretch',m['stretch'],'join',m['join']) if isinstance(m,dict) and 'map' in m else m)
    pickle.dump(ok,open(sys.argv[3],'wb'))
