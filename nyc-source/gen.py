import pickle,json,math,re,collections,base64,zlib,sys
import numpy as np,shapely
from shapely.geometry import *
from shapely.ops import unary_union,linemerge,polygonize,snap
from shapely import STRtree
import mapbox_earcut as ear
F=97.436;OX,OY=968500.,258500.;S=3.9
W=lambda p:np.c_[(np.asarray(p,float)[:,0]-OX)/F,(OY-np.asarray(p,float)[:,1])/F]/S
rows,land,_,B=pickle.load(open('../nyc/stage1.pkl','rb'));D0,meta,_,nj=pickle.load(open('../nyc/stage2.pkl','rb'))
conv=lambda g:shapely.transform(g,W)
land=conv(land);nj=conv(nj);box=shapely.box(-2.5,-6,103,213)
DM=3.0
# ---- named streets, best first
OK={1,3,7,10}
seg=collections.defaultdict(list)
for p,ty,td,w,nm,bo in rows:
    if not isinstance(nm,str) or ty not in(1,3) or str(td).endswith('|V') and ty==1:continue
    if re.search(r'PED|BIKE|PATH|OPAS|GREENWAY|ENTRANCE|EXIT|RAMP| RP|HIGH LINE|EXPY|FDR|PKWY|PKY|DRIVEWAY|SVC|SERVICE| EN | ET |CIR|TRANSVERSE|TUNL|HWY|BRG|BRDG|BRIDGE',nm):continue
    q=W(p)
    if len(q)<2:continue
    l=LineString(q)
    if l.length<.01 or not box.intersects(l):continue
    seg[(nm,bo)].append((l,w if w==w and w else 34))
print(len(seg),'names',list(seg)[:5],{k[1] for k in seg})
BIG=re.compile(r'^(BROADWAY|CANAL ST|HOUSTON ST|[EW] HOUSTON ST|FLATBUSH AVE|ATLANTIC AVE|QUEENS BLVD|GRAND CONCOURSE|NORTHERN BLVD|DELANCEY ST|BOWERY|BEDFORD AVE|METROPOLITAN AVE|EASTERN|OCEAN|FULTON ST|4 AVE|MYRTLE AVE|JAMAICA AVE|ROOSEVELT AVE|[EW] (14|23|34|42|57|72|86|96|110|125|145|155|181|178|149|138|161|170|TREMONT|FORDHAM).*(ST|AVE|RD))$|^(1|2|3|5|6|7|8|9|10|11|12|PARK|MADISON|LEXINGTON|AMSTERDAM|COLUMBUS|WEST END|LENOX|AVE OF THE AMERICAS|WEST|SOUTH|CHURCH|WATER|TRINITY|ST NICHOLAS|FT WASHINGTON|YORK)( AVE| ST| PL)?$')
cand=[]
for (nm,bo),L in seg.items():
    tot=sum(l.length for l,_ in L);w=np.average([w for _,w in L],weights=[l.length for l,_ in L])
    cand.append((tot*(w/40)**1.2*(5 if BIG.search(nm) else 1),nm,bo,L,w))
cand.sort(key=lambda c:-c[0])
acc=[];tree=None;cells=collections.defaultdict(list)
def ang(l):
    c=l.coords;return math.atan2(c[-1][1]-c[0][1],c[-1][0]-c[0][0])%math.pi
def clash(l,key):
    m=l.interpolate(.5,normalized=True);a=ang(l);i,j=int(m.x//DM),int(m.y//DM)
    for u in range(i-1,i+2):
        for v in range(j-1,j+2):
            for q,b,k in cells[(u,v)]:
                if k==key:continue
                d=abs(a-b);d=min(d,math.pi-d)
                if d<.6 and q.distance(m)<DM*(.62 if BIG.search(key[0]) and BIG.search(k[0]) else 1):return True
    return False
for sc,nm,bo,L,w in cand:
    big=bool(BIG.search(nm))
    if sum(l.length for l,_ in L)<4 and not big:continue
    ln=linemerge([l for l,_ in L]) if len(L)>1 else L[0][0];parts=list(getattr(ln,'geoms',[ln]))
    for part in parts:
        pp=[LineString([part.interpolate(a),*[Point(c) for c in part.coords if a<part.project(Point(c))<b],part.interpolate(b)]) for a,b in zip(np.arange(0,part.length,.5),list(np.arange(.5,part.length,.5))+[part.length]) if b-a>.02]
        ok=[not clash(l,(nm,bo)) for l in pp]
        # keep stretches at least 3 long
        i=0
        while i<len(ok):
            if not ok[i]:i+=1;continue
            j=i
            while j<len(ok) and ok[j]:j+=1
            if (j-i)*.5>=(2 if big else 3.4):
                for l in pp[i:j]:
                    m=l.interpolate(.5,normalized=True);cells[(int(m.x//DM),int(m.y//DM))].append((l,ang(l),(nm,bo)));acc.append((l,nm,w))
            i=j
print('kept pieces',len(acc),'length',sum(l.length for l,_,_ in acc))
geo=[l for l,_,_ in acc];at_=STRtree(geo)
# ---- bridges between boroughs: real bridge lines
def named(rx,types=(3,4)):
    r=[LineString(W(p)) for p,ty,td,w,nm,bo in rows if isinstance(nm,str) and ty in types and re.search(rx,nm)];return r
U=lambda *a:[(x/S,y/S) for x,y in a]
inner=[]
def span(name,rx,t,ends=None):
    L=named(rx);g=unary_union(L) if L else None
    print(name,len(L),None if g is None else [round(v*S,0) for v in g.bounds]);return g
for a in [('Brooklyn Bridge',r'^BROOKLYN BR'),('Manhattan Bridge',r'^MANHATTAN BR'),('Williamsburg Bridge',r'^WILLIAMSBURG BR'),('Queensboro Bridge',r'^ED KOCH|^QUEENSBORO'),('Triborough',r'^RFK|TRIBORO|ROBERT F'),('Queens Midtown Tunnel',r'MIDTOWN TUNL'),('Brooklyn Battery Tunnel',r'CAREY|BATTERY TUNL'),('GWB',r'^GEORGE WASH'),('Lincoln',r'^LINCOLN TUNL'),('Holland',r'^HOLLAND TUNL'),('Willis',r'WILLIS'),('Third',r'^3 AVE BR|THIRD AVE BR'),('Madison',r'MADISON AVE BR'),('145',r'145 ST BR'),('Macombs',r'MACOMB'),('Wash',r'^WASHINGTON BR'),('University',r'UNIVERSITY H'),('Broadway',r'BROADWAY BR'),('Pulaski',r'PULASKI'),('Greenpoint',r'GREENPOINT AVE BR'),('138',r'138')]:span(*a,3)
pickle.dump((acc,),open('acc.pkl','wb'))
import cv2
K=10;im=np.full((2164,1000+150,3),(150,170,120),'u1')
def P(c):return np.round((np.asarray(c)[:,:2]+[2,0])*K).astype(int)
for g in (land,nj):
    for p in getattr(g,'geoms',[g]):cv2.fillPoly(im,[P(p.exterior.coords)],(215,235,245))
for l,_,w in acc:cv2.polylines(im,[P(l.coords)],False,(60,60,60),3 if w>55 else 2)
cv2.imwrite('acc.png',im)
