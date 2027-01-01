"""Two highways out by land, for every place that is joined to the mainland. They go into the map as roads (kind 5). python3 roads.py [days|hook]"""
import json,math,sys,heapq,pickle,cv2,numpy as np,shapely
from shapely.geometry import Point,LineString,Polygon,box
from shapely.ops import unary_union
import os
OUT='/home/claude/elasticlines/island/daily/'
def smooth(P,n=5):
    P=np.array(P,float)
    for _ in range(n):P[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4
    return P
def lay(m,home,land,down,eh=2.0,want=96):
    """home the city, land everything dry, down: the land side is south"""
    m['edges']=[e for e in m['edges'] if e[2]!=5];used=max(max(e[0],e[1]) for e in m['edges'])+1;m['nodes']=m['nodes'][:used]
    N=m['nodes'];deg={};rim=set()
    for a,b,t,*_ in m['edges']:
        for q in(a,b):deg[q]=deg.get(q,0)+1
        if t==2:rim|={a,b}
    gx0,gy0,gx1,gy1=-60,-110,160,330;W,H=gx1-gx0,gy1-gy0;M=np.zeros((H,W),np.uint8)
    def fill(g,v):
        for q in getattr(g,'geoms',[g]):
            if q.geom_type=='Polygon':
                cv2.fillPoly(M,[np.round((np.array(q.exterior.coords)[:,:2]-[gx0,gy0])).astype(np.int32)],v)
                for i in q.interiors:cv2.fillPoly(M,[np.round((np.array(i.coords)[:,:2]-[gx0,gy0])).astype(np.int32)],0)
    fill(land,1);fill(home.buffer(-2.6),0);D=cv2.distanceTransform(M,cv2.DIST_L2,5)
    hy=home.bounds[3] if down else home.bounds[1]
    # where the city meets the land: street corners that look out on dry ground
    out=land.difference(home.buffer(.2));c=[]
    for k in rim:
        x,y=N[k]
        if deg.get(k,0)<2 or not out.buffer(-.5).intersects(Point(x,y).buffer(5.5)):continue
        c.append(k)
    assert len(c)>=2,'no corners on the land side'
    out=[]
    def run(k,block):
        x,y=N[k];s=(int(round(x-gx0)),int(round(y-gy0)));dist={s:0};prev={};h=[(0,s)];seen=set()
        while h:
            d,q=heapq.heappop(h)
            if q in seen:continue
            seen.add(q)
            Y=q[1]+gy0
            if (Y-hy if down else hy-Y)>want or d>40 and not 3<q[0]<W-4 or d>40 and not 3<q[1]<H-4:
                P=[q]
                while P[-1] in prev:P.append(prev[P[-1]])
                return d,[(a+gx0,b+gy0) for a,b in P[::-1]]
            for dx in(-1,0,1):
                for dy in(-1,0,1):
                    n=(q[0]+dx,q[1]+dy)
                    if (not dx and not dy) or not(0<=n[0]<W and 0<=n[1]<H) or n in seen:continue
                    st=math.hypot(n[0]-s[0],n[1]-s[1])
                    if not M[n[1],n[0]]:
                        if st>4.5:continue
                        k2=6
                    else:k2=1+max(0,eh+2.2-D[n[1],n[0]])*1.1
                    if block is not None:
                        b=block[n[1],n[0]];
                        if b<2*eh+.6:k2+=14 if st>3 else 2
                        k2+=max(0,16-b)*.10
                    c2=d+math.hypot(dx,dy)*k2
                    if c2<dist.get(n,1e9):dist[n]=c2;prev[n]=q;heapq.heappush(h,(c2,n))
        return None
    R=[]
    for k in c:
        r=run(k,None)
        if r:R.append((r[0],k,r[1]))
    assert R,('no way out by land',m and [N[k] for k in c]);R.sort(key=lambda z:z[0]);best=None
    # the pair that leaves the city furthest apart without a silly detour
    for _,k,P in R[:10]:
        B=np.ones((H,W),np.uint8);cv2.polylines(B,[np.round(np.array(P)-[gx0,gy0]).astype(np.int32)],False,0,1);B=cv2.distanceTransform(B,cv2.DIST_L2,5)
        for _,k2,_2 in R[:10]:
            ap=math.dist(N[k],N[k2])
            if k2==k or ap<2*eh+2:continue
            r=run(k2,B)
            if r and (best is None or r[0]+_-1.6*min(ap,30)<best[0]):best=(r[0]+_-1.6*min(ap,30),(k,P),(k2,r[1]))
    assert best,'only room for one';two=sorted(best[1:],key=lambda z:N[z[0]][0])
    for nm,(k,P) in zip(('West Highway','East Highway'),two):
        P=smooth([N[k]]+[q for i,q in enumerate(P) if i and (i%3==0 or i==len(P)-1)],4);L=LineString(P);n=int(L.length/2.2);P=[L.interpolate(i/n,normalized=True).coords[0] for i in range(n+1)];P=smooth(P,6)
        N.append([round(float(P[-1][0]),3),round(float(P[-1][1]),3)]);m['edges'].append([k,len(N)-1,5,eh,nm,np.round(P,3).tolist()]);out.append((nm,round(L.length),[round(x) for x in N[k]],[round(x) for x in N[-1]],'nearest shore',round(min(land.boundary.distance(Point(*q)) for q in P[2:]),1)))
    return out
SAY=' <b>By land.</b> Two highways lead out, but the moment the evacuation starts they jam with cars and trucks. Nothing will clear them.'
if __name__=='__main__':
    if 'days' in sys.argv:
        from daily import prepare
        from isl import days
        F=dict(pickle.load(open('fourteen.pkl','rb')))
        for k,d,m in days():
            p=pickle.load(open('twin_p.pkl','rb')) if k=='2026-12-31' else prepare(F[k]);L=d['level']
            if p['D'].is_empty:continue
            print(k,L['short'],*lay(m,p['home'],p['tot'],p['south']))
            L.pop('block',None);h=L['help']
            for z in(' The land side is on fire.',' The army has closed the land side.',' Mountains close off the land side.',SAY):h=h.replace(z,'')
            L['help']=h.replace('</p><p><b>Daily puzzle.',SAY+'</p><p><b>Daily puzzle.',1);open(OUT+k+'.js','w').write('window.DAILY='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';\nconst MAP='+json.dumps(m,separators=(',',':'))+';\n')
        for f in os.listdir(OUT):
            if f.endswith('-block.webp'):os.remove(OUT+f)
    if 'hook' in sys.argv:
        f='/home/claude/elasticlines/island/sandyhook.js';t=open(f).read();i=t.index('{');m,j=json.JSONDecoder().raw_decode(t[i:]);land=Polygon(m['land'][0]['p']).buffer(0);y=max(q[1] for b in m['blocks'] for q in b['p'])+2.6;c=land.intersection(box(-99,-99,199,y));c=max(getattr(c,'geoms',[c]),key=lambda q:q.area)
        print('hook',land.bounds,*lay(m,c,land,True,1.05,min(96,land.bounds[3]-y-2)));open(f,'w').write(t[:i]+json.dumps(m,separators=(',',':'))+t[i+j:])
