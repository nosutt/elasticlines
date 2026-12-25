import json,math,random
import numpy as np
from shapely.geometry import Polygon,LineString,Point,MultiLineString
from shapely.ops import unary_union,polygonize,linemerge
import mapbox_earcut as ear
random.seed(4)
def cat(P,closed=True,k=8):
    n=len(P);o=[]
    g=(lambda i:P[i%n]) if closed else (lambda i:P[max(0,min(n-1,i))])
    for i in range(n if closed else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for j in range(k):
            t=j/k;o.append(tuple(.5*(2*b[m]+(c[m]-a[m])*t+(2*a[m]-5*b[m]+4*c[m]-d[m])*t*t+(3*b[m]-a[m]-3*c[m]+d[m])*t**3) for m in(0,1)))
    if not closed:o.append(tuple(P[-1]))
    return o
isl=Polygon(cat([(18,56),(30,54.6),(44,54.4),(57,54.4),(70,54.6),(82,56),(84.5,66),(81.5,82),(76.5,98),(70,114),(63,130),(57,144),(50,153),(43,146),(37,131),(30,114),(23.5,98),(18.5,82),(15.5,66)]))
west=Polygon([(-70,59)]+cat([(-3,60),(4,66),(6,78),(9,90),(14,104),(19,118),(25,133),(31,147),(36,160),(40,175),(42,192),(42,240)],False)+[(-70,240)])
east=Polygon([(170,58)]+cat([(103,59),(96,66),(94,78),(91,90),(86,104),(81,118),(75,133),(69,147),(64,160),(60,175),(58,192),(58,240)],False)+[(170,240)])
# bent grid: the angle turns as you go down the island, the way old downtowns do
inner=isl.buffer(-3.3)
ring=LineString(list(isl.buffer(-2.1).simplify(.12).exterior.coords))
def warp(u,v):
    y=90+v;a=math.radians(-2+16*max(0,min(1,(y-62)/70)))
    return(50+u*math.cos(a)-0.0*v+(y-90)*-.03,y+u*math.sin(a))
L=[]
for i,u in enumerate(np.arange(-30,31,7.6)):L.append(LineString([warp(u+.8*math.sin(v*.05+i),v) for v in np.arange(-80,80,2)]))
for j,v in enumerate(np.arange(-78,78,5.7)):L.append(LineString([warp(u,v+.5*math.sin(u*.12+j*1.7)) for u in np.arange(-40,41,2)]))
bway=LineString(cat([(47,149),(48,128),(44,108),(37,88),(30,70),(26,50)],False))
L=[x.intersection(inner.buffer(1.25)) for x in L]
ways=unary_union(L+[bway.intersection(isl.buffer(-2.0)),ring])
polys=[p for p in polygonize(ways)]
# drop some streets so blocks vary; keep the graph planar by merging small neighbours
def key(p):return(round(p[0],3),round(p[1],3))
segs=[g for g in ways.geoms]
def dissolve(polys):
    done=True
    while done:
        done=False;polys.sort(key=lambda p:p.area)
        for i,p in enumerate(polys):
            if p.area>17 and not getattr(p,'_m',0):break
            best=None;bl=0
            for q in polys:
                if q is p:continue
                l=p.boundary.intersection(q.boundary).length
                if l>bl and p.area+q.area<75:bl=l;best=q
            if best is not None and bl>1.2:
                m=unary_union([p,best]);
                if m.geom_type=='Polygon' and not m.interiors:
                    polys.remove(p);polys.remove(best);polys.append(m);done=True;break
    return polys
polys=dissolve(polys)
for _ in range(16):
    p=random.choice(polys);c=[q for q in polys if q is not p and p.boundary.intersection(q.boundary).length>4 and p.area+q.area<72]
    if c:
        q=random.choice(c);m=unary_union([p,q])
        if m.geom_type=='Polygon' and not m.interiors:polys.remove(p);polys.remove(q);polys.append(m)
net=unary_union([p.exterior for p in polys])
net=linemerge(net) if net.geom_type!='LineString' else net
edges=[list(g.coords) for g in net.geoms]
# crossings
cross=[('West Bridge',3,(16.4,69),(5,67.5)),('West Tunnel',4,(38,121),(20.5,121)),('East Tunnel',4,(76,72),(94.5,71)),('East Bridge',3,(68,116.5),(81.5,118))]
nodes={}
def nid(p):
    k=key(p)
    if k not in nodes:nodes[k]=len(nodes)
    return nodes[k]
deg={}
for e in edges:
    for p in(e[0],e[-1]):deg[key(p)]=deg.get(key(p),0)+1
E=[]
rb=ring.buffer(.35)
for e in edges:
    ls=LineString(e);r=rb.contains(ls);b=bway.buffer(.6).intersection(ls).length>.7*ls.length
    e=list(ls.simplify(.06).coords);E.append(dict(a=nid(e[0]),b=nid(e[-1]),p=e,t=2 if r else 1,h=1.05 if r else .95 if b else .74,n='Shore road' if r else 'Broad street' if b else 'Street'))
for n,t,a,b in cross:
    k=min((p for p in deg if deg[p]>2),key=lambda p:math.hypot(p[0]-a[0],p[1]-a[1]));P=[k,((k[0]+b[0])/2,(k[1]+b[1])/2+(-.7 if t==3 else .9)),b]
    P=[tuple(q) for q in cat([P[0],P[1],P[2]],False,6)];E.append(dict(a=nid(P[0]),b=nid(P[-1]),p=P,t=t,h=1.15,n=n))
N=[None]*len(nodes)
for k,i in nodes.items():N[i]=k
def tri(poly):
    r=[np.array(poly.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in poly.interiors];v=np.vstack(r);return v,ear.triangulate_float64(v,np.cumsum([len(x) for x in r])).tolist()
B=[]
hw={}
want=dict(hospital=[(27,82),(61,116)],school=[(74,64),(38,112),(47,136)],church=[(46,66),(66,88),(56,126)])
parks=[(62,60),(50,146),(34,96)]
shapes=[]
for p in polys:
    q=p.buffer(-.62)
    if q.geom_type!='Polygon':q=max(q.geoms,key=lambda g:g.area)
    # wider streets take more off
    for e in E:
        if e['h']>.8 and e['t']<3:q=q.difference(LineString(e['p']).buffer(e['h']*.98))
    if q.geom_type!='Polygon':q=max(q.geoms,key=lambda g:g.area)
    q=q.buffer(-.25).buffer(.25)
    if q.is_empty or q.area<2:continue
    if q.geom_type!='Polygon':q=max(q.geoms,key=lambda g:g.area)
    shapes.append((p,q.simplify(.05)))
kind={}
for k,cs in want.items():
    for c in cs:
        i=min((i for i in range(len(shapes)) if i not in kind and shapes[i][1].area>13),key=lambda i:shapes[i][1].centroid.distance(Point(c)));kind[i]=k
for c in parks:
    i=min((i for i in range(len(shapes)) if i not in kind),key=lambda i:shapes[i][1].centroid.distance(Point(c)));kind[i]='park'
for i,(p,q) in enumerate(shapes):
    v,t=tri(q);es=[j for j,e in enumerate(E) if e['t']<3 and p.boundary.buffer(.08).contains(LineString(e['p']).interpolate(.5,normalized=True))]
    c=q.representative_point() if not q.contains(q.centroid) else q.centroid
    B.append(dict(p=[[round(a,3),round(b,3)] for a,b in v.tolist()],t=t,k=kind.get(i,''),a=round(q.area,2),c=[round(c.x,2),round(c.y,2)],e=es))
lines=[('Red','#C81E35',[(-34,95),(4,94),(20,90),(31,85),(37,77),(45,71),(54,73),(58,82),(55,94),(50,105),(51,118),(61,128),(78,133),(100,136),(134,138)]),
('Blue','#1D56A5',[(-34,131),(14,130),(28,123),(37,113),(42,103),(49,95),(59,89),(71,87),(84,89),(100,91),(134,92)]),
('Yellow','#DDA71A',[(-34,82),(4,82),(17,79),(25,70),(36,63),(52,60),(65,63),(68,72),(60,83),(51,93),(45,105),(44,119),(49,133),(60,145),(80,154),(134,161)]),
('Green','#0C8A4C',[(-34,154),(22,152),(37,143),(45,128),(48,111),(53,97),(61,84),(70,73),(80,63),(96,61),(134,61)]),
('Brown','#83552F',[(-34,109),(8,109),(24,105),(36,100),(48,98),(59,100),(68,105),(82,107),(134,106)])]
LN=[];ST=[]
for n,c,P in lines:
    p=LineString(cat(P,False,14));g=p.intersection(isl.buffer(-3.5));g=max(g.geoms,key=lambda x:x.length) if g.geom_type!='LineString' else g
    s0=p.project(Point(g.coords[0]));s1=p.project(Point(g.coords[-1]));m=max(3,round((s1-s0)/16));LN.append((n,c,p,[s0+(s1-s0)*(k+.35)/(m-.3) for k in range(m)]))
def near(s,p):return p.interpolate(s)
# the junction: every line has a platform where the lines cross
J=Point(51,97);stn=[dict(x=J.x,y=J.y,l=[])]
res=[]
for n,c,p,S in LN:
    sj=p.project(J);stops=[(sj,0)] if p.interpolate(sj).distance(J)<7 else []
    for s in S:
        q=p.interpolate(s)
        if q.distance(J)<8:continue
        o=[(i,d) for i,d in((i,math.hypot(w['x']-q.x,w['y']-q.y)) for i,w in enumerate(stn) if i) if d<5.5]
        if o:i=min(o,key=lambda z:z[1])[0];s=p.project(Point(stn[i]['x'],stn[i]['y']))
        else:stn.append(dict(x=q.x,y=q.y,l=[]));i=len(stn)-1
        if all(i!=k for _,k in stops):stops.append((s,i))
    res.append(dict(n=n,c=c,p=[[round(a,3),round(b,3)] for a,b in p.simplify(.02).coords],s=sorted([[round(s,2),i] for s,i in stops])))
jp=[LN[i][2].interpolate(LN[i][2].project(J)) for i in range(5)];stn[0]['x']=sum(a.x for a in jp)/5;stn[0]['y']=sum(a.y for a in jp)/5
def poly(g):v,t=tri(g);return dict(p=np.round(v,3).tolist(),t=t)
D=dict(land=[poly(isl),poly(west),poly(east)],nodes=[[round(a,3),round(b,3)] for a,b in N],edges=[[e['a'],e['b'],e['t'],e['h'],e['n'],[[round(x,3),round(y,3)] for x,y in e['p']]] for e in E],blocks=B,lines=res,st=[[round(s['x'],2),round(s['y'],2)] for s in stn])
js='const MAP='+json.dumps(D,separators=(',',':'))+';\n'
open('/home/claude/elasticlines/island/island-data.js','w').write(js)
print(len(js),'nodes',len(N),'edges',len(E),'blocks',len(B),'stations',len(stn),[len(r['s']) for r in res],{k:sum(b['k']==k for b in B) for k in('hospital','school','church','park')},min(len(b['e']) for b in B))
import cairocffi as cairo
S=8;sf=cairo.ImageSurface(cairo.FORMAT_RGB24,100*S,172*S);x=cairo.Context(sf);x.scale(S,S);x.set_source_rgb(.6,.74,.7);x.paint()
def pth(P,cl=True):
    x.move_to(*P[0]);[x.line_to(*q) for q in P[1:]]
    if cl:x.close_path()
for g in(isl,west,east):pth(list(g.exterior.coords));x.set_source_rgb(.93,.87,.77);x.fill()
for b in B:pth(b['p']);x.set_source_rgb(*{'':(.6,.78,.92),'park':(.7,.8,.62),'hospital':(.9,.5,.5),'school':(.95,.8,.4),'church':(.6,.5,.8)}[b['k']]);x.fill()
for e in E:
    if e['t']>2:pth(e['p'],False);x.set_source_rgb(.7,.6,.4);x.set_line_width(2);x.stroke()
for r in res:pth(r['p'],False);x.set_source_rgb(*[int(r['c'][i:i+2],16)/255 for i in(1,3,5)]);x.set_line_width(.7);x.stroke()
for s in stn:x.arc(s['x'],s['y'],1,0,7);x.set_source_rgb(0,0,0);x.fill()
sf.write_to_png('/home/claude/isl/map.png')
