# the spot in his screenshot: East River, the hospital, a chopper of pink, a ferry of orange. Real map, real renderer
import sys,json,os,shutil,base64,numpy as np,cv2
from playwright.sync_api import sync_playwright as S
from stage import sheet
SRC='/home/claude/elasticlines/island'
JS="""(C)=>{G.startEvac();for(let i=0;i<24*C.t;i++)G.step(1/24);G.cam.z=C.z;G.cam.x=C.cx;G.cam.y=C.cy;G.setCam();G.sizes();G.draw();const w=innerWidth/G.cssu,x0=G.cam.x-w/2,y0=G.cam.y-w/2,W=(x,y)=>[x0+x*w/100,y0+y*w/100];let s=11;const R=()=>{s=(s*16807)%2147483647;return s/2147483647};
for(let i=0;i<80;i++){G.advance(1/12);const a=(G.boil*.92)%(Math.PI/2);if(a>C.rot&&a<C.rot+.2)break}
for(let L=290;L>0;L-=.25){G.left=L;G.step(1/2400);if((G.front-y0)/w*100>=C.sea)break}
const OR={ink:C.orange},PK={ink:C.pink},P=(p,o)=>({x:p[0],y:p[1],r:C.r*(.94+.13*R()),k0:R(),st:'walk',sp:1,...o});
const T=G.trains.slice();G.trains.length=0;for(const[n,x,y,dir]of C.trains){const l=G.lines.find(l=>l.n===n||l.name===n),t=T.find(t=>t.l===l);T.splice(T.indexOf(t),1);const p=W(x,y);let k=0,b=1e9;for(let i=0;i<=l.m;i++){const d=Math.hypot(l.x[i]-p[0],l.y[i]-p[1]);if(d<b){b=d;k=i}}const q=k/l.m*l.len;t.u=dir>0?q:2*l.len-q;t.dwell=99;t.riders=[];t.last=null;t.lost=0;t.dark=null;G.trains.push(t)}
G.lines.forEach(l=>{l.trains=l.trains.filter(t=>G.trains.includes(t))});for(let i=0;i<3;i++)G.step(1/2400);
G.trains.forEach(t=>{t.lost=0;t.dark=null});G.cars.length=0;G.people.length=0;const S=[[[-.27,-.05],[.03,.07],[.29,-.05]],[[-.24,.06],[.06,-.06],[.3,.05]],[[-.28,.03],[0,-.07],[.27,.06]]];
G.trains.forEach((t,j)=>t.cars.forEach((c,i)=>{for(const[u,v]of S[(i+j)%3])G.people.push(P([c.x+c.ux*u*G.Z.tL-c.uy*v*G.Z.tW,c.y+c.uy*u*G.Z.tL+c.ux*v*G.Z.tW],{st:'ride'}))}));
for(const d of C.dots)G.people.push(P(d));for(const d of C.dead)G.people.push(P(W(...d),{st:'swim',w:9}));
for(const b of G.homes)b.line=b.y0+(b.y1-b.y0)*C.full;
const V=G.craft.slice();G.craft.length=0;for(const q of C.craft){const v=V.find(v=>v.kind===q.kind);V.splice(V.indexOf(v),1);[v.x,v.y]=W(...q.at);v.ux=Math.cos(q.a);v.uy=Math.sin(q.a);v.big=q.big;v.v=0;v.st='go';v.riders=Array.from({length:q.n},()=>q.c?{grp:q.c==='p'?PK:OR}:{});G.craft.push(v)}
G.draw();return[document.getElementById('c').toDataURL('image/png'),(G.front-y0)/w*100,[x0,y0,w],G.Z.dot]}"""
def shoot(C,px=1520):
    d='/tmp/east';os.makedirs(d,exist_ok=True);shutil.copy(SRC+'/island-data.js',d);h=open(SRC+'/index.html').read()
    for a,b in(('let sharp=3','let sharp=40'),('for(const[x,y,hot]of trouble)','for(const[x,y,hot]of [])'),('  drawRoutes();\n','\n'),('clocks();rings();','')):
        assert a in h,a;h=h.replace(a,b)
    open(d+'/index.html','w').write(h);css=C['css']
    with S() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':css,'height':int(css/.62)+2},device_scale_factor=px/css);g.on('pageerror',lambda e:print('ERR',e.message));g.route('**/rpc/**',lambda r:r.abort());g.goto('file://'+d+'/index.html?film');g.wait_for_function('window.G')
        u,f,box,dot=g.evaluate(JS,C);b.close();print('box',box,'dot',dot)
    print('front %',round(f,1));im=cv2.imdecode(np.frombuffer(base64.b64decode(u.split(',')[1]),np.uint8),1);H,W=im.shape[:2];y=(H-W)//2;C['box']=box;C['dot']=dot;return cv2.resize(im[y:y+W],(1024,1024),interpolation=cv2.INTER_AREA)
import re,random,math
from shapely.geometry import Polygon,LineString,Point
M=json.loads(re.search(r'MAP=(.*?);?\s*$',open(SRC+'/island-data.js').read(),re.S).group(1))
def crowd(box,dot,n,avoid,seed=3,gap=2.05):
    random.seed(seed);x0,y0,w=box;at=lambda x,y:(x0+x*w/100,y0+y*w/100)
    land=max((Polygon(g['p']) for g in M['land'] if Polygon(g['p']).buffer(0).contains(Point(at(45,60)))),key=lambda p:p.area).buffer(-dot*1.7)
    B=[Polygon(b['p']).buffer(dot*.95) for b in M['blocks'] if b['k']!='park'];L=[LineString(l['p']).buffer(1.2) for l in M['lines'] if l['n'] in('2','A','4')]
    A=[Point(at(x,y)).buffer(r*w/100) for x,y,r in avoid];P=[];hub=[]
    ok=lambda x,y:-2<(x-x0)/w*100<102 and 15<(y-y0)/w*100<103 and land.contains(Point(x,y)) and not any(q.contains(Point(x,y)) for q in B+L+A)
    t=0
    while len(P)<n and t<60000:
        t+=1
        if P and random.random()<.72:   # people bunch up, the way they do in the game
            a,b=random.choice(P);k=random.random()*6.283;r=dot*random.uniform(gap,gap+.5);x,y=a+r*math.cos(k),b+r*math.sin(k)
        else:x,y=at(random.uniform(0,75),random.uniform(15,102))
        if ok(x,y) and all(math.hypot(x-a,y-b)>dot*gap for a,b in P):P.append((x,y))
    print('dots',len(P));return P
BASE=dict(css=285,z=6,cx=57.6,cy=142.2,t=20,rot=.5,sea=9,r=1.12,full=.7,pink=[.80,.27,.57],orange=[.93,.52,.12],trains=[('2',47,46,1),('A',76,48,1),('4',27,86,1)],dots=[],dead=[(14,10),(35,8),(66,9)],
  craft=[dict(kind='heli',at=(50,62),a=.05,big=1.3,n=3,c='p'),dict(kind='boat',at=(86,67),a=1.0,big=1.6,n=8),dict(kind='boat',at=(67,87),a=.1,big=1.6,n=8,c='o')])
if __name__=='__main__':
    o=shoot(BASE);C=dict(BASE);C['dots']=crowd(C['box'],C['dot']*C['r'],48,[(46,62,9),(56,62,10),(37,61,5),(0,50,14),(52,15,9),(23,54,5),(18,63,5.5),(17.5,73,5.5),(23,83,6.5),(48,38,7),(57,43,7)]);o=shoot(C)
    import os
    for n in(180,192,512):cv2.imwrite(f'/home/claude/icon/icon-{n}.png',cv2.resize(o,(n,n),interpolation=cv2.INTER_AREA))
    cv2.imwrite('evacuate-icon-battery.png',o);sheet([o],'evacuate-app-icon-preview.png',1000)
