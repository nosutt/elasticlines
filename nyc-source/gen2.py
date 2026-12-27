import re
exec(open('gen.py').read().split('# ---- named streets')[0])
acc,=pickle.load(open('acc.pkl','rb'))
isle=[p for p in getattr(land,'geoms',[land]) if p.area>60];print('isles',[(round(p.area),[round(v) for v in p.representative_point().coords[0]]) for p in isle])
def isl_of(q):
    for i,p in enumerate(isle):
        if p.buffer(.3).contains(q):return i
L=unary_union([l for l,_,_ in acc]);L=linemerge(L);L=[l for l in getattr(L,'geoms',[L]) if isl_of(l.interpolate(.5,normalized=True)) is not None and box.contains(l.interpolate(.5,normalized=True))]
NM=[(l,n,w) for l,n,w in acc];tn=STRtree([l for l,_,_ in NM])
landb=land.buffer(.25);shapely.prepare(landb)
def key(p):return(round(p[0],3),round(p[1],3))
def node(LL):
    g=unary_union([shapely.set_precision(l,.001) for l in LL]);g=linemerge(g) if g.geom_type!='LineString' else g;return[l for l in getattr(g,'geoms',[g]) if l.length>.02]
def ends(LL):
    d=collections.Counter()
    for l in LL:d[key(l.coords[0])]+=1;d[key(l.coords[-1])]+=1
    return d
L=node(L)
for rnd_,reach in ((0,4.2),(1,4.2),(2,6)):
    d=ends(L);T=STRtree(L);new=[]
    for l in L:
        for c in (l.coords[:],l.coords[::-1]):
            if d[key(c[-1])]!=1:continue
            e=c[-1];b=LineString(c[::-1]).interpolate(min(1.2,l.length));u=np.array([e[0]-b.x,e[1]-b.y]);u/=np.hypot(*u) or 1
            best=None
            for a in (0,.15,-.15,.35,-.35,.7,-.7):
                r=np.array([u[0]*math.cos(a)-u[1]*math.sin(a),u[0]*math.sin(a)+u[1]*math.cos(a)]);ray=LineString([np.array(e)+r*.03,np.array(e)+r*reach])
                for i in T.query(ray):
                    x=ray.intersection(L[i])
                    if x.is_empty:continue
                    for q in getattr(x,'geoms',[x]):
                        q=Point(q.coords[0]);m=math.hypot(q.x-e[0],q.y-e[1])*(1+abs(a)*1.5)
                        s=LineString([e,(e[0]+(q.x-e[0])*1.004,e[1]+(q.y-e[1])*1.004)])
                        if (best is None or m<best[0]) and landb.contains(s):best=(m,s)
                if best and a==0:break
            if best:new.append(best[1])
    L=node(L+new);print('joined',len(new),'open ends',sum(v==1 for v in ends(L).values()))
# snap close corners together
def merge(LL,eps):
    P=list(ends(LL));T=STRtree([Point(p) for p in P]);rep={}
    for i,p in enumerate(P):
        if p in rep:continue
        for j in T.query(Point(p).buffer(eps)):
            if P[j] not in rep:rep[P[j]]=p
    o=[]
    for l in LL:
        a,b=rep[key(l.coords[0])],rep[key(l.coords[-1])]
        if a==b and l.length<3*eps:continue
        o.append(LineString([a]+list(l.coords)[1:-1]+[b]))
    return node(o)
L=merge(L,.75);L=merge(L,.75)
V=lambda x,y:(x/3.9,y/3.9)
SP=[('Brooklyn Bridge',5,V(150,613),V(192,670)),('Manhattan Bridge',5,V(178,603),V(202,663)),('Williamsburg Bridge',5,V(204,593),V(270,620)),('Queensboro Bridge',5,V(262,447),V(318,481)),('Triborough Bridge',5,V(352,287),V(393,373)),('Queens Midtown Tunnel',6,V(243,481),V(290,503)),('Brooklyn Battery Tunnel',6,V(122,640),V(144,726)),('Willis Avenue Bridge',5,V(358,277),V(379,259)),('Madison Avenue Bridge',5,V(344,231),V(360,237)),('145 Street Bridge',5,V(343,208),V(361,214)),('Macombs Dam Bridge',5,V(333,171),V(363,186)),('Washington Bridge',5,V(359,105),V(383,118)),('University Heights Bridge',5,V(395,47),V(407,54)),('Pulaski Bridge',5,V(298,497),V(299,528))]
XX=[('George Washington Bridge',3,V(320,99),V(262,82)),('Lincoln Tunnel',4,V(168,438),V(100,404)),('Holland Tunnel',4,V(131,561),V(73,548))]
def nearend(LL,p,side=None):
    d=ends(LL);return min((k for k in d if d[k]>1),key=lambda k:math.hypot(k[0]-p[0],k[1]-p[1]))
def prune(LL,fixed):
    while True:
        d=ends(LL);o=[l for l in LL if all(d[key(l.coords[i])]>1 or key(l.coords[i]) in fixed for i in(0,-1))]
        if len(o)==len(LL):return LL
        LL=node(o)
L=prune(L,set())
spans=[]
for n,t,a,b in SP+XX:
    a2=nearend(L,a);b2=nearend(L,b) if t>4 else b;print(n,[round(math.hypot(a2[0]-a[0],a2[1]-a[1]),1),round(math.hypot(b2[0]-b[0],b2[1]-b[1]),1)]);spans.append((n,t,a2,b2))
# one connected town
import networkx as nx
G=nx.Graph()
for i,l in enumerate(L):G.add_edge(key(l.coords[0]),key(l.coords[-1]))
for n,t,a,b in spans:G.add_edge(a,b)
cc=sorted(nx.connected_components(G),key=len,reverse=True);print('pieces',[len(c) for c in cc][:8])
L=[l for l in L if key(l.coords[0]) in cc[0]]
# corners
nid={};N=[]
def nd(p):
    p=key(p)
    if p not in nid:nid[p]=len(N);N.append(p)
    return nid[p]
E=[]
for l in L:
    s=l.simplify(.05);m=l.interpolate(.5,normalized=True);i=tn.nearest(m);w=NM[i][2] if NM[i][0].distance(m)<.3 else 34;big=w>=60 or bool(re.match(r'BROADWAY|CANAL|BOWERY|FLATBUSH|ATLANTIC AVE|QUEENS BLVD',NM[i][1]))
    E.append(dict(a=nd(s.coords[0]),b=nd(s.coords[-1]),p=list(s.coords),t=2 if big else 1,h=.5 if big else .4,n=NM[i][1]))
for n,t,a,b in spans:
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;k=.03 if t in(3,5) else .05;P=[a,(mx-(b[1]-a[1])*k,my+(b[0]-a[0])*k),b]
    q=[tuple((1-u)**2*P[0][i]+2*u*(1-u)*P[1][i]+u*u*P[2][i] for i in(0,1)) for u in np.linspace(0,1,7)];E.append(dict(a=nd(a),b=nd(b),p=q,t=t,h=.62 if t<5 else .5,n=n))
# faces and the real blocks inside them
faces=[f for f in polygonize([LineString(e['p']) for e in E if e['t']<3]) if f.area>.4];print('nodes',len(N),'edges',len(E),'faces',len(faces),'median area',round(np.median([f.area for f in faces]),1))
# merge tiny faces into neighbours for homes only
raw=zlib.decompress(base64.b64decode(re.search(r'"z":"([^"]+)"',open('../nyc/nyc-data.js').read()).group(1)))
bp=D0['blocks_p'];bc=D0['blocks_c'].reshape(-1,3).astype(int);br=D0['blocks_r'].astype(int);bt=D0['blocks_t'].astype(int);pk=D0['park']
pts=bp.reshape(-1,2).astype(float)
pts=(pts/60-[72,45])/3.9
FT=STRtree(faces);o=r=t=0;real=[]
for k,(nv,nr,nt) in enumerate(bc):
    v=pts[o:o+nv];tr=bt[t:t+nt*3].reshape(-1,3);A=.5*np.abs((v[tr[:,1],0]-v[tr[:,0],0])*(v[tr[:,2],1]-v[tr[:,0],1])-(v[tr[:,2],0]-v[tr[:,0],0])*(v[tr[:,1],1]-v[tr[:,0],1]));c=(v[tr].mean(1)*A[:,None]).sum(0)/max(A.sum(),1e-9)
    ext=v[:br[r]];real.append(dict(v=v,t=tr,ext=ext,a=A.sum(),c=c,park=int(pk[k])));o+=nv;r+=nr;t+=nt*3
print('real blocks',len(real),'area',sum(b['a'] for b in real))
hold=collections.defaultdict(list)
for b in real:
    if b['park']:b['h']=-1;continue
    p=Point(b['c'])
    if not(-1.5<p.x<102.5 and -4<p.y<213):b['h']=-1;continue
    i=[i for i in FT.query(p) if faces[i].contains(p)];i=i[0] if i else FT.nearest(p)
    if faces[i].distance(p)>3.2:b['h']=-1;continue
    b['h']=int(i);hold[int(i)].append(b)
homes=[];ix={}
ET=STRtree([LineString(e['p']) for e in E])
for i,f in enumerate(faces):
    a=sum(b['a'] for b in hold[i])
    if a<.5:continue
    es=[int(j) for j in ET.query(f.buffer(.05)) if E[j]['t']<3 and f.boundary.buffer(.06).contains(LineString(E[j]['p']).interpolate(.5,normalized=True))]
    if not es:continue
    c=f.centroid if f.contains(f.centroid) else f.representative_point();ix[i]=len(homes)
    allv=np.vstack([b['ext'] for b in hold[i]])
    homes.append(dict(p=[[round(x,2),round(y,2)] for x,y in list(f.simplify(.06).exterior.coords)[:-1]],a=round(float(a),2),c=[round(c.x,2),round(c.y,2)],e=es,k='',y=[round(float(allv[:,1].min()),2),round(float(allv[:,1].max()),2)],x=[round(float(allv[:,0].min()),2),round(float(allv[:,0].max()),2)]))
print('homes',len(homes),'loose blocks',sum(1 for b in real if b['h']<0 and not b['park']))
ll=lambda la,lo:((((lo+73.9882)*276300+987730)-968500)/97.436/3.9,(258500-((la-40.7490)*364400+212170))/97.436/3.9)
want=dict(hospital=[(40.7390,-73.9753),(40.7900,-73.9526),(40.8404,-73.9423),(40.8170,-73.9240),(40.6900,-73.9777),(40.7690,-73.9540),(40.7445,-73.8860)],church=[(40.7585,-73.9760),(40.8038,-73.9619),(40.7081,-74.0125),(40.6930,-73.9930),(40.7336,-73.9990),(40.6760,-73.9500)],school=[(40.8075,-73.9626),(40.7178,-74.0139),(40.8200,-73.9493),(40.6890,-73.9765),(40.7295,-73.9965),(40.7560,-73.9190),(40.7680,-73.9640)])
for k,cs in want.items():
    for la,lo in cs:
        p=ll(la,lo);h=min((h for h in homes if not h['k']),key=lambda h:math.hypot(h['c'][0]-p[0],h['c'][1]-p[1]));h['k']=k
def boro(x,y):
    p=Point(x,y)
    return max(range(len(isle)),key=lambda i:-isle[i].distance(p))
man=[i for i,p in enumerate(isle) if p.contains(Point(200/3.9,460/3.9))][0]
for h in homes:h['w']=round(h['a']*(2.4 if boro(*h['c'])==man else 1),2)
# drawing mesh: every real block, tagged with its neighborhood
LB=shapely.box(-18.4,-11.5,117,227)
mv=[];mh=[];mt=[];n0=0
for b in real:
    mv.append(b['v']);mt.append(b['t']+n0);n0+=len(b['v']);mh+= [ix.get(b['h'],65535) if not b['park'] else 65534]*len(b['v'])
mv=np.vstack(mv);mt=np.vstack(mt);print('verts',len(mv),'tris',len(mt))
# lines
def cr(P):
    for _ in range(2):
        q=[P[0]]
        for a,b in zip(P,P[1:]):q+=[[a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25],[a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75]]
        P=q+[P[-1]]
    return P
COL={'1':'#C81E35','2':'#C81E35','4':'#0C8A4C','6':'#0C8A4C','7':'#8A3796','A':'#1D56A5','E':'#1D56A5','D':'#DF6C12','F':'#DF6C12','Q':'#DDA71A','R':'#DDA71A','J':'#83552F','G':'#6B9A2D','L':'#6F7680','PATH':'#256C94','NJ Transit':'#B5461B'}
LANE={'2':1,'6':1,'E':1,'D':1,'R':1}
GRP={'1':'Red','2':'Red','4':'Green','6':'Green','7':'Purple','A':'Blue','E':'Blue','D':'Orange','F':'Orange','Q':'Yellow','R':'Yellow','J':'Brown','G':'Lime','L':'Gray','PATH':'PATH','NJ Transit':'NJ Transit'}
stn=[];lines=[]
def station(x,y):
    b=min(((math.hypot(s[0]-x,s[1]-y),i) for i,s in enumerate(stn)),default=(9,0))
    if b[0]<1.75:return b[1]
    stn.append([x,y]);return len(stn)-1
fr=shapely.box(-18,-10,116,226)
for R in meta['routes']:
    if R['n'] not in COL:continue
    P=(np.array(R['P'])/3.9);ls=LineString(P).simplify(.05);S_=[]
    for s,i in R['s']:
        x,y=np.array(meta['stations'][i][1:3])/3.9
        if not(-2<x<102 and -3<y<213):continue
        k=station(x,y);s2=ls.project(Point(stn[k]))
        if all(k!=q[1] and abs(q[0]-s2)>1.7 for q in S_):S_.append([round(s2,2),k])
    lines.append(dict(n=R['n'],c=COL[R['n']],g=GRP[R['n']],lane=LANE.get(R['n'],0),p=np.round(np.array(ls.coords),2).tolist(),s=sorted(S_)))
for R in meta['rail']:
    P=cr([[a/3.9,b/3.9] for a,b in R['P']]);ls=LineString(P).simplify(.03);S_=[]
    if ls.coords[0][0]>-18:   # carry the Jersey end off the picture
        c=list(ls.coords);u=np.array(c[0])-np.array(c[2]);u=u/np.hypot(*u);end=np.array(c[0]);ex=[tuple(end+np.array([-1,.12])*(end[0]+19)),tuple(end+u*3)];ls=LineString(ex+c)
    for (x,y),n in zip(R['P'],R['s']):
        x/=3.9;y/=3.9
        if not n or landing if False else (not n):continue
        if land.distance(Point(x,y))>.5:continue
        q=ls.interpolate(ls.project(Point(x,y)));k=station(q.x,q.y);s2=ls.project(Point(stn[k]))
        if all(k!=z[1] for z in S_):S_.append([round(s2,2),k])
    lines.append(dict(n=R['n'],c=COL[R['n']],g=GRP[R['n']],lane=0,p=np.round(np.array(ls.coords),2).tolist(),s=sorted(S_)))
# ---- fewer stations: hubs first, then whatever is a thumb's width away from every one kept
RMIN=7.2
where=collections.defaultdict(set)
for i,l in enumerate(lines):
    for s_,k in l['s']:where[k].add(l['g'])
jersey={max(l['s'])[1] for l in lines if l['g'] in('PATH','NJ Transit')}
def rank(k):
    x,y=stn[k];near=set()
    for l in lines:
        if LineString(l['p']).distance(Point(x,y))<1.6:near.add(l['g'])
    return (-(k in jersey),-len(near),-len(where[k]),abs(y-110))
keep=[]
for k in sorted(where,key=rank):
    if k in jersey or all(math.hypot(stn[k][0]-stn[q][0],stn[k][1]-stn[q][1])>=RMIN for q in keep):keep.append(k)
ns=[stn[k] for k in keep]
for l in lines:
    ls=LineString(l['p']);o=[]
    for i,(x,y) in enumerate(ns):
        p=Point(x,y)
        if (ls.distance(p)<1.6 or keep[i] in jersey and any(k==keep[i] for _,k in l['s'])) and any(math.hypot(stn[k][0]-x,stn[k][1]-y)<4.5 for _,k in l['s']):o.append([round(ls.project(p),2),i])
    l['s']=sorted(o)
used=sorted({i for l in lines for _,i in l['s']});ix2={i:j for j,i in enumerate(used)};stn=[ns[i] for i in used]
for l in lines:l['s']=[[a,ix2[b]] for a,b in l['s']]
print('closest pair',round(min(math.hypot(a[0]-b[0],a[1]-b[1]) for i,a in enumerate(stn) for b in stn[:i]),2))
print('stations',len(stn),[(l['n'],round(LineString(l['p']).length),len(l['s']),l['p'][0],l['p'][-1]) for l in lines])
def poly(g,tol):
    g=g.intersection(LB.buffer(2)).buffer(.12).buffer(-.12);o=[]
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.area<.6:continue
        p=p.simplify(tol);r=[np.array(p.exterior.coords)[:-1]]+[np.array(q.coords)[:-1] for q in p.interiors if Polygon(q).area>.3];v=np.vstack(r);t=ear.triangulate_float64(v,np.cumsum([len(x) for x in r]));o.append(dict(p=np.round(v,2).tolist(),t=t.tolist(),n=len(r[0])))
    return o
wide=lambda g:shapely.transform(g,lambda a:a)
ld=[dict(g,k=1) for g in poly(land,.045)]+[dict(g,k=2) for g in poly(nj,.045)];print('land pieces',len(ld),sum(len(g['p']) for g in ld))
blob=b'';hdr=[]
for a in (np.round((mv+[20,14])*250).clip(0,65535).astype('<u2'),np.array(mh,'<u2'),mt.astype('<u4')):b=a.tobytes();hdr.append([len(blob),a.size]);blob+=b+b'\0'*(-len(b)%4)
D=dict(land=ld,nodes=[[round(a,3),round(b,3)] for a,b in N],edges=[[e['a'],e['b'],e['t'],e['h'],e['n'],[[round(x,2),round(y,2)] for x,y in e['p']]] for e in E],blocks=homes,lines=lines,st=[[round(a,2),round(b,2)] for a,b in stn],mesh=dict(h=hdr,z=base64.b64encode(zlib.compress(blob,9)).decode()))
js='/* Real New York. Streets: NYC Open Data street centerlines (via github.com/kjhealy/nycstreets), thinned to main streets. Subway: MTA GTFS (via github.com/kjhealy/nycroutes). Shorelines: NYC borough boundaries (github.com/nycehs/NYC_geography) and GSHHG for New Jersey. Some positions are approximate. */\nconst MAP='+json.dumps(D,separators=(',',':'))+';\n'
import os;os.makedirs('out',exist_ok=True);open('out/nyc-data.js','w').write(js);print(len(js)//1024,'KB')
import cv2
K=10;im=np.full((2300,1350,3),(150,170,120),'u1');P=lambda c:np.round((np.asarray(c)[:,:2]+[18,6])*K).astype(int)
for g in ld:cv2.fillPoly(im,[P(g['p'][:g['n']])],(215,235,245))
for b in real:
    if b['park']:c=(160,205,165)
    elif b['h'] in ix:h=ix[b['h']];c=(230-(h*37%50),190+(h*53%40),130+(h*71%80))
    else:c=(205,205,205)
    cv2.fillPoly(im,[P(b['ext'])],c)
for e in E:cv2.polylines(im,[P(e['p'])],False,(40,40,40) if e['t']<3 else (0,0,220),2 if e['t']!=2 else 3,cv2.LINE_AA)
for h in homes:
    if h['k']:cv2.circle(im,tuple(P([h['c']])[0]),9,dict(hospital=(0,0,255),church=(200,0,200),school=(0,140,255))[h['k']],-1)
cv2.imwrite('map.png',im)
