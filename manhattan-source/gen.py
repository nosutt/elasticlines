import json,random
from prep import *
import mapbox_earcut as ear
random.seed(4)
def cat(P,closed=True,k=8):
    n=len(P);o=[];g=(lambda i:P[i%n]) if closed else (lambda i:P[max(0,min(n-1,i))])
    for i in range(n if closed else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for j in range(k):
            t=j/k;o.append(tuple(.5*(2*b[m]+(c[m]-a[m])*t+(2*a[m]-5*b[m]+4*c[m]-d[m])*t*t+(3*b[m]-a[m]-3*c[m]+d[m])*t**3) for m in(0,1)))
    if not closed:o.append(tuple(P[-1]))
    return o
big=lambda g:max(getattr(g,'geoms',[g]),key=lambda q:q.area)
F2=lambda g:shapely.transform(g,lambda a:(a-[X0,y59])*K+[50,42])
# ---- shores: the real ones, without the piers, and cut off by open sea above 59th Street
def soft(g,r):return big(g.buffer(-r).buffer(2*r).buffer(-r))
isl=soft(F2(man).intersection(shapely.box(-50,40.6,200,400)),1.6).buffer(-1.4).buffer(1.4).simplify(.12)
isl=Polygon(big(isl).exterior)
rest=unary_union([F2(p) for p in parts if p is not man and p.area*K*K>400])
east=soft(rest.intersection(shapely.box(60,47,300,400)),1.3);east=Polygon(east.exterior)
wy=[(-60,45)]+[(-60,400)]
nj2=G(nj);nj2=unary_union([nj2,shapely.box(-120,46,-9,400).intersection(shapely.box(-120,46,-12,400))]);west=soft(nj2.intersection(shapely.box(-90,47,60,330)),1.3);west=Polygon(west.exterior)
def wavy(g,x0,x1):   # a ragged shoreline where the sea has taken the north
    top=[(x,47+1.2*math.sin(x*.21)+.8*math.sin(x*.53+1)) for x in np.arange(x0,x1,1.5)]
    return big(g.difference(Polygon([(x0,0)]+top+[(x1,0)]))).buffer(-1.2).buffer(1.2)
west=big(wavy(west,-95,70));east=big(wavy(east,55,305))
west=Polygon(west.exterior).intersection(shapely.box(-70,0,100,240)).simplify(.08);east=Polygon(east.exterior).intersection(shapely.box(0,0,170,240)).simplify(.08);west,east=big(west),big(east)
def even(g,step=2.1):   # evenly spaced, rounded shoreline
    r=g.exterior;n=int(r.length/step);P=[r.interpolate(i/n,normalized=True).coords[0] for i in range(n)]
    for _ in range(2):P=[tuple((P[i-1][m]+2*P[i][m]+P[(i+1)%n][m])/4 for m in(0,1)) for i in range(n)]
    q=Polygon(cat(P,True,3));return q if q.is_valid else big(q.buffer(0))
isl,west,east=even(isl,1.9),even(west),even(east)
print('island',[round(v) for v in isl.bounds],round(isl.area),'gaps',round(isl.distance(west),1),round(isl.distance(east),1))
# ---- main streets, by their real names
NAMES='''11 AVE|10 AVE|8 AVE|AVE OF THE AMERICAS|5 AVE|PARK AVE|PARK AVE S|3 AVE|1 AVE|AVE B|AVE D|HUDSON ST|VARICK ST|7 AVE S|W BROADWAY|BROADWAY|BOWERY|ALLEN ST|PITT ST|ESSEX ST|GREENWICH AVE|CHRISTOPHER ST|BLEECKER ST|W HOUSTON ST|E HOUSTON ST|SPRING ST|KENMARE ST|DELANCEY ST|GRAND ST|CANAL ST|WORTH ST|CHAMBERS ST|PARK ROW|FULTON ST|VESEY ST|WALL ST|MADISON ST|E BROADWAY|GREENWICH ST|N MOORE ST|PEARL ST|WILLIAM ST'''.split('|')
for n in (57,52,47,42,38,34,28,23,18,14,10,6):NAMES+=[f'W {n} ST',f'E {n} ST']
NAMES.remove('W 10 ST');NAMES.remove('W 6 ST') if 'W 6 ST' in NAMES else 0
inner=isl.buffer(-3.0);ringp=big(isl.buffer(-2.2)).simplify(.15);ring=LineString(cat(list(ringp.simplify(.5).exterior.coords)[:-1],True,5)+[cat(list(ringp.simplify(.5).exterior.coords)[:-1],True,5)[0]])
seg=collections.defaultdict(list)
for p,ty,td,w,nm,bo in rows:
    if bo!='1' or ty!=1 or nm not in NAMES or str(td).endswith('|V'):continue
    q=LineString(T(px(p)))
    if q.length>.01 and q.intersects(inner):seg[nm].append(q)
print('missing',[n for n in NAMES if n not in seg])
L=[]
for n in NAMES:
    if n not in seg:continue
    # one centre line per street: divided avenues collapse
    b=unary_union(seg[n]);m=linemerge(b) if b.geom_type!='LineString' else b
    for g in sorted(getattr(m,'geoms',[m]),key=lambda g:-g.length):
        if g.length<1.2:continue
        o=[l for l,nn in L if nn==n]
        if o and unary_union(o).buffer(.8).intersection(g).length>.5*g.length:continue
        L.append((g.simplify(.12),n))
lines0=L;poly=Polygon(ring)
def key(p):return(round(p[0],3),round(p[1],3))
def node(LL):
    g=unary_union([shapely.set_precision(l,.001) for l in LL]);g=linemerge(g) if g.geom_type!='LineString' else g;return[l for l in getattr(g,'geoms',[g]) if l.length>.02]
def ends(LL):
    d=collections.Counter()
    for l in LL:d[key(l.coords[0])]+=1;d[key(l.coords[-1])]+=1
    return d
L=[]
for l,_ in lines0:
    c=l.intersection(poly.buffer(-.05))
    L+=[g for g in getattr(c,'geoms',[c]) if g.geom_type=='LineString' and g.length>1]
L=node(L+[ring])
from shapely import STRtree
for reach in(5,7,9):
    d=ends(L);Tn=STRtree(L);new=[]
    for l in L:
        for cs in (l.coords[:],l.coords[::-1]):
            if d[key(cs[-1])]!=1:continue
            e=cs[-1];b=LineString(cs[::-1]).interpolate(min(1.5,l.length));u=np.array([e[0]-b.x,e[1]-b.y]);u/=np.hypot(*u) or 1;best=None
            for a in(0,.2,-.2,.5,-.5,.9,-.9):
                r=np.array([u[0]*math.cos(a)-u[1]*math.sin(a),u[0]*math.sin(a)+u[1]*math.cos(a)]);ray=LineString([np.array(e)+r*.03,np.array(e)+r*reach])
                for i in Tn.query(ray):
                    x=ray.intersection(L[i])
                    for q in ([] if x.is_empty else getattr(x,'geoms',[x])):
                        q=q.coords[0];m=math.hypot(q[0]-e[0],q[1]-e[1])*(1+abs(a))
                        if best is None or m<best[0]:best=(m,LineString([e,(e[0]+(q[0]-e[0])*1.004,e[1]+(q[1]-e[1])*1.004)]))
                if best and a==0:break
            if best:new.append(best[1])
    L=node(L+new)
def merge(LL,eps):
    P=list(ends(LL));Tn=STRtree([Point(p) for p in P]);rep={}
    for p in P:
        if p in rep:continue
        for j in Tn.query(Point(p).buffer(eps)):
            if P[j] not in rep:rep[P[j]]=p
    o=[]
    for l in LL:
        a,b=rep[key(l.coords[0])],rep[key(l.coords[-1])]
        if a==b and l.length<3*eps:continue
        o.append(LineString([a]+list(l.coords)[1:-1]+[b]))
    return node(o)
L=merge(L,1.3);L=merge(L,1.3)
while True:
    d=ends(L);o=[l for l in L if d[key(l.coords[0])]>1 and d[key(l.coords[-1])]>1]
    if len(o)==len(L):break
    L=node(o)
polys=[p for p in polygonize(L)] if 0 else [p for p in shapely.ops.polygonize(L)]
def dissolve(polys,small,most):
    done=True
    while done:
        done=False;polys.sort(key=lambda p:p.area)
        for p in polys:
            thin=p.buffer(-1.25).is_empty
            if p.area>small and not thin:continue
            best=None;bl=0
            for q in polys:
                if q is p:continue
                l=p.boundary.intersection(q.boundary).length
                if l>bl and p.area+q.area<most:bl=l;best=q
            if best is not None and bl>1:
                m=unary_union([p,best])
                if m.geom_type=='Polygon' and not m.interiors:polys.remove(p);polys.remove(best);polys.append(m);done=True;break
    return polys
polys=dissolve(polys,16,80)
net=unary_union([p.exterior for p in polys]);net=linemerge(net);edges=[g for g in getattr(net,'geoms',[net])]
cross=[('Lincoln Tunnel',4,(27,67),(-4,61.5)),('Holland Tunnel',4,(39,120.5),(9,118.5)),('Williamsburg Bridge',3,(80,113),(95,110)),('Brooklyn Bridge',3,(58,131),(74,139))]
nodes={}
def nid(p):
    k=key(p)
    if k not in nodes:nodes[k]=len(nodes)
    return nodes[k]
deg=ends(edges);E=[];rb=ring.buffer(.5);bw=unary_union(seg['BROADWAY']).buffer(.9)
for ls in edges:
    r=rb.contains(ls);b=bw.intersection(ls).length>.6*ls.length;e=list(ls.simplify(.1).coords)
    E.append(dict(a=nid(e[0]),b=nid(e[-1]),p=e,t=2 if r else 1,h=1.1 if r or b else .92,n='Shore road' if r else 'Broadway' if b else 'Street'))
for n,t,a,b in cross:
    k=min((p for p in deg if deg[p]>2),key=lambda p:math.hypot(p[0]-a[0],p[1]-a[1]));P=[k,((k[0]+b[0])/2,(k[1]+b[1])/2+(-.7 if t==3 else .9)),b];P=[tuple(q) for q in cat(P,False,6)];E.append(dict(a=nid(P[0]),b=nid(P[-1]),p=P,t=t,h=1.1,n=n));print(n,'from',k,'ends on land',(west if b[0]<50 else east).contains(Point(b)))
N=[None]*len(nodes)
for k,i in nodes.items():N[i]=k
def tri(p):
    r=[np.array(p.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in p.interiors];v=np.vstack(r);return v,ear.triangulate_float64(v,np.cumsum([len(x) for x in r])).tolist()
ll=lambda la,lo:tuple(T([[(((lo+73.9882)*276300+987730)-OX)/F,(OY-((la-40.7490)*364400+212170))/F]])[0])
want=dict(hospital=[(40.7390,-73.9753),(40.7103,-74.0050)],school=[(40.7178,-74.0139),(40.7295,-73.9965),(40.7470,-73.9950)],church=[(40.7585,-73.9760),(40.7081,-74.0125),(40.7317,-73.9920)])
parks=[(40.7359,-73.9911),(40.7265,-73.9815),(40.7536,-73.9832),(40.7033,-74.0160),(40.7308,-73.9973)]
shapes=[];streets=unary_union([LineString(e['p']).buffer(e['h']*.94) for e in E if e['t']<3])
for p in polys:
    q=p.difference(streets)
    if q.is_empty:continue
    q=big(q).buffer(-.3).buffer(.3)
    if q.is_empty or q.area<2.5:continue
    shapes.append((p,big(q).simplify(.05)))
kind={}
for k,cs in want.items():
    for c in cs:c=Point(ll(*c));i=min((i for i in range(len(shapes)) if i not in kind and shapes[i][1].area>9),key=lambda i:shapes[i][1].centroid.distance(c));kind[i]=k
for c in parks:
    c=Point(ll(*c));i=min((i for i in range(len(shapes)) if i not in kind),key=lambda i:shapes[i][1].centroid.distance(c));kind[i]='park'
Bk=[]
for i,(p,q) in enumerate(shapes):
    v,t=tri(q);es=[j for j,e in enumerate(E) if e['t']<3 and p.boundary.buffer(.12).contains(LineString(e['p']).interpolate(.5,normalized=True))];c=q.centroid if q.contains(q.centroid) else q.representative_point()
    if not es:es=[min((j for j,e in enumerate(E) if e['t']<3),key=lambda j:LineString(E[j]['p']).distance(c))]
    Bk.append(dict(p=[[round(a,3),round(b,3)] for a,b in v.tolist()],t=t,k=kind.get(i,''),a=round(q.area,2),c=[round(c.x,2),round(c.y,2)],e=es))
# ---- subway, straightened the way the subway map does it
ST=dict(CC=(36.4,45),S57=(42.3,45.3),L59=(54.6,44.6),B50=(35.4,53.2),L51=(54.6,53),TS=(40.8,61.8),PA=(35.1,61.8),GC=(53.2,61.8),HY=(24.6,70.5),PEN=(37.4,71.4),HER=(44.2,71.4),L33=(52.8,72),B23=(35.6,82.4),P23=(45.4,82.4),L23=(53,82.4),B14=(35.4,93),R14=(42,93),US=(52.6,93),A1=(66,93),CHR=(36.6,103.4),W4=(43.6,102.4),AST=(53,102.4),HOU=(40.6,112.6),SPR=(46.4,112.6),PRI=(52.8,112),CAR=(42.4,121.6),CAB=(47.9,122),CAY=(53.5,121.4),WTC=(48.2,132.4),BB=(55.2,130.4),FUL=(54.4,138),BG=(50.6,147))
LN=[('2','Red','#C81E35',[('CC',.9),(38.6,53),('TS',-.8),(39.4,66),('PEN',1.2),(39.6,82),('R14',-1.6),('CHR',1),('HOU',0),('CAR',0),(43.6,127.5),('WTC',-.9),(51,135.6),('FUL',-.4),(60,143.5),(70,147.5),(82,146),(92,151),(110,153),(134,157)]),
('A','Blue','#1D56A5',[('CC',-.9),('B50',0),('PA',0),('PEN',-1.2),('B23',0),('B14',0),(37.6,97.8),('W4',0),('SPR',0),('CAB',0),('WTC',.9),(50.5,134.6),('FUL',.6),(64,141.5),(76,142),(88,148),(108,147),(134,143)]),
('4','Green','#0C8A4C',[('L59',0),('L51',0),('GC',0),('L33',0),('L23',0),('US',1.1),('AST',1.7),('PRI',1.6),('CAY',1.2),('BB',0),('FUL',.9),(52.6,142.8),('BG',0),(55,152),(66,156),(82,153.5),(98,157),(134,168)]),
('N','Yellow','#DDA71A',[('S57',0),('TS',1),('HER',.4),('P23',1.4),('US',-1.1),('AST',-1.7),('PRI',-1.6),('CAY',-1.2),(59.5,122.6),(68,128),(80,137),(94,145),(112,156),(134,172)]),
('7','Purple','#8A3796',[('HY',0),(24.8,65),(28.4,62.3),('PA',None),('TS',0),(47,61.8),('GC',0),(66,61.6),(80,61.4),(92,58.6),(104,55),(134,52)]),
('L','Gray','#6F7680',[('B14',0),('R14',0),('US',0),('A1',0),(78,93.4),(92,96),(108,98.5),(134,94)]),
('PATH','PATH','#256C94',[('HER',-.8),('P23',-1.4),('R14',1.6),(42.6,97.4),('CHR',-1),(26,109.5),(12,113.8),(-10,113),(-40,110)]),
('PATH','PATH','#256C94',[('WTC',0),(40,136),(26,141),(8,144),(-12,141),(-40,136)])]
ids=list(ST);res=[]
for n,g,c,P in LN:
    Q=[];S_=[]
    for q in P:
        if isinstance(q[0],str):
            if q[1] is None:continue
            x,y=ST[q[0]];q2=(x+q[1],y) if n not in('L',) else (x,y);Q.append(q2);S_.append((q[0],q2))
        else:Q.append(q)
    ls=LineString(cat(Q,False,12));res.append(dict(n=n,g=g,c=c,p=[[round(a,3),round(b,3)] for a,b in ls.simplify(.02).coords],s=sorted([round(ls.project(Point(q)),2),ids.index(i)] for i,q in S_)))
d=sorted((math.hypot(ST[a][0]-ST[b][0],ST[a][1]-ST[b][1]),a,b) for i,a in enumerate(ids) for b in ids[:i]);print('closest stations',[(round(x,1),a,b) for x,a,b in d[:4]],'off land',[k for k,p in ST.items() if not isl.contains(Point(p))])
def pl(g):v,t=tri(g);return dict(p=np.round(v,3).tolist(),t=t)
D=dict(land=[pl(isl),pl(west),pl(east)],nodes=[[round(a,3),round(b,3)] for a,b in N],edges=[[e['a'],e['b'],e['t'],e['h'],e['n'],[[round(x,3),round(y,3)] for x,y in e['p']]] for e in E],blocks=Bk,lines=res,st=[[round(x,2),round(y,2)] for x,y in ST.values()])
import os;os.makedirs('out',exist_ok=True)
js='/* Manhattan below 59th Street, simplified from real maps: NYC Open Data street centerlines (via github.com/kjhealy/nycstreets), NYC borough boundaries (github.com/nycehs/NYC_geography), GSHHG shoreline. Subway routes are straightened. */\nconst MAP='+json.dumps(D,separators=(',',':'))+';\n'
open('out/island-data.js','w').write(js);print(len(js)//1024,'KB nodes',len(N),'edges',len(E),'blocks',len(Bk),'area',round(sum(b['a'] for b in Bk)),{k:sum(b['k']==k for b in Bk) for k in('hospital','school','church','park')})
import cv2;Z=10;im=np.full((172*Z,130*Z,3),(170,185,140),'u1');P=lambda c:np.round((np.asarray(c)[:,:2]+[15,0])*Z).astype(int)
for g in(isl,west,east):cv2.fillPoly(im,[P(g.exterior.coords)],(200,222,236))
for b in Bk:cv2.fillPoly(im,[P(b['p'])],{'':(230,195,150),'park':(160,205,165),'hospital':(120,120,240),'school':(110,200,240),'church':(210,140,170)}[b['k']])
for e in E:
    if e['t']>2:cv2.polylines(im,[P(e['p'])],False,(60,120,170),14)
for r in res:h=r['c'][1:];cv2.polylines(im,[P(r['p'])],False,(int(h[4:],16),int(h[2:4],16),int(h[:2],16)),5,cv2.LINE_AA)
for k,p in ST.items():cv2.circle(im,tuple(P([p])[0]),7,(0,0,0),-1);cv2.circle(im,tuple(P([p])[0]),4,(255,255,255),-1)
cv2.imwrite('map.png',im)
