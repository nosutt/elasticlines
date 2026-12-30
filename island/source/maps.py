"""Invented islands for Evacuate: the same map format as Manhattan, drawn from a few numbers."""
import json,random,math,collections,numpy as np,shapely,os,sys,cv2
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union,linemerge,polygonize
from shapely import STRtree
import mapbox_earcut as ear
src=open('/home/claude/manh/gen.py').read()
def grab(a,b):i=src.index(a);return src[i:src.index(b,i)]
for a,b in(('def cat(','big='),('def key(','def node('),('def node(','def ends('),('def ends(','L=[]\nfor l,_'),('def merge(','L=merge(L,1.3)'),('def dissolve(','polys=dissolve('),('def tri(','ll=')):exec(grab(a,b))
big=lambda g:max(getattr(g,'geoms',[g]),key=lambda q:q.area)
def even(g,step=2.0):
    r=g.exterior;n=int(r.length/step);P=[r.interpolate(i/n,normalized=True).coords[0] for i in range(n)]
    for _ in range(2):P=[tuple((P[i-1][m]+2*P[i][m]+P[(i+1)%n][m])/4 for m in(0,1)) for i in range(n)]
    q=Polygon(cat(P,True,3));return q if q.is_valid else big(q.buffer(0))
def wob(P,a,rng):   # a hand-drawn edge
    ph=[rng.uniform(0,6.28) for _ in range(3)];n=len(P);o=[]
    for i,(x,y) in enumerate(P):
        x2,y2=P[(i+1)%n];x0,y0=P[i-1];tx,ty=x2-x0,y2-y0;m=math.hypot(tx,ty) or 1;t=i/n*6.283;d=a*(math.sin(3*t+ph[0])*.5+math.sin(7*t+ph[1])*.35+math.sin(13*t+ph[2])*.25);o.append((x-ty/m*d,y+tx/m*d))
    return o
def shore(side,X):   # mainland, with a ragged top where the sea has taken the north
    Y=np.arange(48,232,2.);E=[(X(y),y) for y in Y];far=-68 if side<0 else 168
    top=[(x,47+1.2*math.sin(x*.21)+.8*math.sin(x*.53+1)) for x in np.linspace(far,E[0][0],24)]
    return Polygon(top+E+[(far,232)]).buffer(-1).buffer(1)
def make(name,isles,west,east,cross,links,ST,LN,kinds,parks,seed=4):
    random.seed(seed);L=[];rings=[]
    for poly,streets in isles:
        r=big(poly.buffer(-2.3)).simplify(.4);c=list(r.exterior.coords)[:-1];c=cat(c,True,3);ring=LineString(c+[c[0]]);rp=Polygon(ring);rings.append(ring)
        g=node([ring]+[l for l in streets if l.intersects(rp)]);L+=[l for l in g if rp.buffer(.03).contains(l)]
    L=merge(node(L),1.5);L=merge(L,1.5)
    while True:
        d=ends(L);o=[l for l in L if d[key(l.coords[0])]>1 and d[key(l.coords[-1])]>1]
        if len(o)==len(L):break
        L=node(o)
    polys=dissolve([p for p in polygonize(L) if any(i.buffer(.1).contains(p) for i,_ in isles)],15,95)
    net=linemerge(unary_union([p.exterior for p in polys]));edges=list(getattr(net,'geoms',[net]));nodes={}
    def nid(p):
        k=key(p)
        if k not in nodes:nodes[k]=len(nodes)
        return nodes[k]
    deg=ends(edges);E=[];rb=unary_union(rings).buffer(.5)
    for ls in edges:
        r=rb.contains(ls);e=list(ls.simplify(.1).coords);E.append(dict(a=nid(e[0]),b=nid(e[-1]),p=e,t=2 if r else 1,h=1.1 if r else .95,n='Shore road' if r else 'Street'))
    near=lambda a:min((p for p in deg if deg[p]>2),key=lambda p:math.hypot(p[0]-a[0],p[1]-a[1]))
    for n,t,a,b in cross:
        k=near(a);P=[k,((k[0]+b[0])/2,(k[1]+b[1])/2+(-.7 if t==3 else .9)),b];P=[tuple(q) for q in cat(P,False,6)];E.append(dict(a=nid(P[0]),b=nid(P[-1]),p=P,t=t,h=1.1,n=n));assert (west if b[0]<50 else east).contains(Point(b)),n
    for n,a,b in links:
        k,q=near(a),near(b);P=[tuple(v) for v in cat([k,((k[0]+q[0])/2+.6,(k[1]+q[1])/2),q],False,5)];E.append(dict(a=nid(P[0]),b=nid(P[-1]),p=P,t=3,h=1.75,n=n))
    N=[None]*len(nodes)
    for k,i in nodes.items():N[i]=k
    streets=unary_union([LineString(e['p']).buffer(e['h']*.94) for e in E if e['t']<3]);shapes=[]
    for p in polys:
        q=p.difference(streets)
        if q.is_empty:continue
        q=big(q).buffer(-.3).buffer(.3)
        if q.is_empty or q.area<3:continue
        shapes.append((p,big(q).simplify(.05)))
    kind={}
    for k,c in kinds+[('park',c) for c in parks]:
        c=Point(c);i=min((i for i in range(len(shapes)) if i not in kind and shapes[i][1].area>12),key=lambda i:shapes[i][1].centroid.distance(c));kind[i]=k
    Bk=[]
    for i,(p,q) in enumerate(shapes):
        v,t=tri(q);es=[j for j,e in enumerate(E) if e['t']<3 and p.boundary.buffer(.12).contains(LineString(e['p']).interpolate(.5,normalized=True))];c=q.centroid if q.contains(q.centroid) else q.representative_point()
        if not es:es=[min((j for j,e in enumerate(E) if e['t']<3),key=lambda j:LineString(E[j]['p']).distance(c))]
        Bk.append(dict(p=np.round(v,3).tolist(),t=t,k=kind.get(i,''),a=round(q.area,2),c=[round(c.x,2),round(c.y,2)],e=es))
    ids=list(ST);res=[]
    for g,c,P in LN:
        Q=[];S_=[]
        for q in P:
            if isinstance(q[0],str):x,y=ST[q[0]];q2=(x+q[1],y+(q[2] if len(q)>2 else 0));Q.append(q2);S_.append((q[0],q2))
            else:Q.append(q)
        ls=LineString(cat(Q,False,12));res.append(dict(n=g,g=g,c=c,p=[[round(a,3),round(b,3)] for a,b in ls.simplify(.02).coords],s=sorted([round(ls.project(Point(q)),2),ids.index(i)] for i,q in S_)))
    land=unary_union([i for i,_ in isles]);off=[k for k,p in ST.items() if not land.contains(Point(p))];assert not off,('stations in the water',off)
    def pl(g,home=0):v,t=tri(g);return dict(p=np.round(v,3).tolist(),t=t,**({'home':1} if home else {}))
    D=dict(land=[pl(isles[0][0],1),pl(west),pl(east)]+[pl(i,1) for i,_ in isles[1:]],nodes=np.round(N,3).tolist(),edges=[[e['a'],e['b'],e['t'],e['h'],e['n'],np.round(np.array(e['p']),3).tolist()] for e in E],blocks=Bk,lines=res,st=[list(p) for p in ST.values()])
    js=json.dumps(D,separators=(',',':'));open(f'out/{name}.js','w').write(f'/* {name}: an invented island */\nconst MAP='+js+';\n')
    print(name,len(js)//1024,'KB nodes',len(N),'edges',len(E),'blocks',len(Bk),'block area',round(sum(b['a'] for b in Bk)),'to shore',round(land.distance(west),1),round(land.distance(east),1))
RED,BLU,GRN,YEL,PUR='#C81E35','#1D56A5','#0C8A4C','#DDA71A','#8A3796'
def crescent():
    rng=random.Random(3);cx,cy=66,100
    at=lambda a,r:(cx+(31+r)*math.cos(a),cy+(43+r)*math.sin(a));A0,A1=math.radians(52),math.radians(308)
    hw=lambda a:13.6*min(1,.62+.75*math.sin((a-A0)/(A1-A0)*math.pi))
    T=np.linspace(A0,A1,60);isl=even(Polygon(wob([at(a,hw(a)) for a in T]+[at(a,-hw(a)) for a in T[::-1]],.9,rng)).buffer(-3).buffer(3))
    S=[LineString([at(a,r) for a in np.linspace(A0-.1,A1+.1,90)]) for r in(-4.6,4.4)]
    S+=[LineString([at(a,-17),at(a,17)]) for a in [math.radians(x+rng.uniform(-1.6,1.6)) for x in np.arange(62,304,12.6)]]
    west=even(shore(-1,lambda y:6+3.2*math.sin(y*.045+.6)+1.2*math.sin(y*.17)),2.1);east=even(shore(1,lambda y:104+2.6*math.sin(y*.05+2)+1.2*math.sin(y*.19)),2.1)
    ST=dict(TIP=(80,64),NOR=(63,57.5),NW=(43.5,66.5),WN=(35.4,84),W=(34.6,101),WS=(37,118),SW=(46,134.5),SOU=(64,142.5),HEEL=(81,136))
    LN=[('Red',RED,[('TIP',0),(72,59.4),('NOR',0),(52,60.4),('NW',0),(38,75),('WN',.9),('W',.9),('WS',.9),(40.6,127),('SW',0,-.9),(54,140),('SOU',0,-.9),(73,141.4),('HEEL',0,-.8),(94,130),(110,128),(134,130)]),
        ('Blue',BLU,[(-40,72),(-8,73),(16,78),('WN',-.9),('W',-.9),(42,108),(56,109),(74,104),(92,98),(110,97),(134,92)]),
        ('Yellow',YEL,[(-40,146),(-10,143),(14,130),('WS',-.9),(36,127),('SW',0,.9),(54,142),('SOU',0,.9),(74,144),('HEEL',0,.9),(94,144),(112,150),(134,160)]),
        ('Green',GRN,[(-40,54),(-6,56),(20,62),('NW',-.9,.6),(52,58.6),('NOR',0,-1.6),(74,56),(92,55),(110,58),(134,55)])]
    make('crescent',[(isl,S)],west,east,[('West Tunnel',4,(22,99),(-3,101)),('North Bridge',3,(86,66),(107,71)),('South Bridge',3,(84,137),(107,139))],[],ST,LN,[('hospital',(52,60)),('church',(33,92)),('school',(40,126)),('hospital',(70,146)),('school',(74,60))],[(36,108),(56,138)])
def twins():
    rng=random.Random(5)
    def isle(cx,cy,rx,ry,n,a):
        P=[(cx+rx*(abs(math.cos(t))**.82)*math.copysign(1,math.cos(t)),cy+ry*(abs(math.sin(t))**.82)*math.copysign(1,math.sin(t))) for t in np.linspace(0,2*math.pi,72,endpoint=False)]
        g=even(Polygon(wob(P,1.5,rng)).buffer(-2).buffer(2));S=[];c,s=math.cos(a),math.sin(a)
        for k in np.arange(-5,6):
            u=k*8.3+rng.uniform(-.7,.7);S.append(LineString([(cx+u*c-60*s*q,cy+u*s+60*c*q) for q in(-1,1)]));v=k*6.6+rng.uniform(-.6,.6);S.append(LineString([(cx+60*c*q-v*s,cy+60*s*q+v*c) for q in(-1,1)]))
        return g,S
    n=isle(48,70,29,23.5,1,-.12);s=isle(53,129,28,24.5,2,.14)
    west=even(shore(-1,lambda y:5+3*math.sin(y*.05+2)+1.2*math.sin(y*.17)),2.1);east=even(shore(1,lambda y:97+3*math.sin(y*.045+4)+1.2*math.sin(y*.19)),2.1)
    ST=dict(NT=(41,55),NW=(29.5,70),NC=(48,71),NE=(66,68),NS=(53,86),SN=(48,113),SW=(34,127),SC=(53,128),SE=(71,124),SS=(58,143))
    LN=[('Green',GRN,[('NT',0),(43,63),('NC',-.9),(50,79),('NS',-.9),(51,99),('SN',.9),(49.6,121),('SC',-.9),(55,136),('SS',0),(68,149),(86,150),(108,154),(134,164)]),
        ('Blue',BLU,[(-40,62),(-6,64),(14,69),('NW',0),('NC',0),('NE',0),(82,68),(100,72),(134,70)]),
        ('Red',RED,[(-40,112),(-8,114),(14,122),('SW',0),(44,129),('SC',.4),(62,126),('SE',0),(86,122),(104,122),(134,118)]),
        ('Yellow',YEL,[('NE',0,1.4),(62,78),('NS',.9),(54,99),('SN',-.9),(40,119),('SW',0,1.4),(16,136),(-8,141),(-40,146)])]
    make('twins',[n,s],west,east,[('West Tunnel',4,(26,134),(-4,131)),('East Bridge',3,(80,130),(101,134))],[('Mill Bridge',(38,92),(41,107)),('Market Bridge',(63,91),(66,106))],ST,LN,[('hospital',(58,60)),('church',(36,78)),('school',(44,60)),('hospital',(44,136)),('church',(66,138)),('school',(62,116))],[(56,78),(48,121)])
os.makedirs('out',exist_ok=True)
if __name__=='__main__':crescent();twins()
