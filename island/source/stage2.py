# a small stage for the game's own renderer. Everything drawn here is drawn by the game
import json,math,random,os,base64,sys,numpy as np,cv2
from shapely.geometry import Polygon,box
import mapbox_earcut as ear
from playwright.sync_api import sync_playwright as S
U=.84;X0=8;Y0=55
W=lambda x,y:[round(X0+U*x,3),round(Y0+U*y,3)]          # picture percent -> game units
def tri(p):v=np.array(p.exterior.coords)[:-1];return dict(p=np.round(v,3).tolist(),t=ear.triangulate_float64(v,np.array([len(v)])).tolist())
def smooth(P,k=10):
    o=[];n=len(P);g=lambda i:P[max(0,min(n-1,i))]
    for i in range(n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for j in range(k):
            t=j/k;o.append([.5*(2*b[m]+(c[m]-a[m])*t+(2*a[m]-5*b[m]+4*c[m]-d[m])*t*t+(3*b[m]-a[m]-3*c[m]+d[m])*t**3) for m in(0,1)])
    return o+[list(P[-1])]
def build(shore,boxes,lines,cross,red=()):
    sh=smooth([W(*p) for p in shore]);land=Polygon(sh+[W(-120,112),W(-120,-25)]);inn=land.buffer(-2.6)
    far=Polygon([(84,192),(150,192),(150,212),(84,212)]);west=Polygon([(-30,192),(8,192),(8,212),(-30,212)])
    low=Polygon([(-52,186),(-52,188),(60,188),(60,186)])
    B=[]
    for b in boxes:
        q=Polygon([W(b[0],b[1]),W(b[2],b[1]),W(b[2],b[3]),W(b[0],b[3])]).intersection(inn)
        if q.is_empty or q.geom_type!='Polygon' or q.area<3:continue
        q=q.buffer(-.55).buffer(.55).simplify(.008);c=q.centroid;B.append(dict(tri(q),k='',a=round(q.area,2),c=[round(c.x,2),round(c.y,2)],e=[0]))
    N=[W(18,14),W(18,35),W(18,56),W(18,72),W(40,35),W(40,56),[40,186],[100,196]]
    E=[[0,1],[1,2],[2,3],[1,4],[2,5],[4,5],[3,6]];ed=[[a,b,1,1.0,'Street',[N[a],N[b]]] for a,b in E]+[[6,7,3,1.4,'Bridge',[N[6],N[7]]]]
    for (a,b,w) in cross:
        i=len(N);N+=[W(*a),W(*b)];ed.append([i,i+1,3,w,'Bridge',[N[i],N[i+1]]]);ed.append([5,i,1,1.0,'Street',[N[5],N[i]]])
    st=[];L=[]
    for n,c,P,S_ in lines:
        q=smooth([W(*p) for p in P],14);k=[]
        for x,y in S_:
            p=W(x,y);d=0;best=(9e9,0)
            for a,b in zip(q,q[1:]):
                m=math.hypot(b[0]-a[0],b[1]-a[1]);e=math.hypot(a[0]-p[0],a[1]-p[1]);best=min(best,(e,d));d+=m
            k.append([round(best[1],2),len(st)]);st.append(p)
        L.append(dict(n=n,c=c,p=np.round(q,3).tolist(),s=k))
    return dict(land=[tri(land),tri(west),tri(far)],nodes=N,edges=ed,blocks=B,lines=L,st=st)
JS="""(C)=>{const W=(x,y)=>[8+.84*x,55+.84*y],R=(()=>{let s=C.seed||7;return()=>{s=(s*16807)%2147483647;return s/2147483647}})();
 G.startEvac();for(let i=0;i<24*40;i++)G.step(1/24);for(let i=0;i<60;i++){G.advance(1/12);const a=(G.boil*.92)%(Math.PI/2);if(a>C.rot&&a<C.rot+.2)break}G.cam.z=1.592;G.cam.x=50;G.cam.y=97;G.setCam();G.sizes();
 G.left=C.left;G.lines.forEach((l,i)=>{l.X=[]});
 const T=G.trains.slice();G.trains.length=0;C.trains.forEach(([li,x,dir],j)=>{const l=G.lines[li],t=T.find(t=>t.l===l);T.splice(T.indexOf(t),1);const X=W(...x);let k=0,b0=1e9;for(let i=0;i<=l.m;i++){const d=Math.hypot(l.x[i]-X[0],l.y[i]-X[1]);if(d<b0){b0=d;k=i}}const s=k/l.m*l.len;t.u=dir>0?s:2*l.len-s;t.dwell=99;t.riders=[];t.last=null;G.trains.push(t)});G.lines.forEach(l=>{l.trains=l.trains.filter(t=>G.trains.includes(t))});
 for(let i=0;i<3;i++)G.step(1/2400);
 for(const b of G.homes){b.n=0;b.line=b.y0-3;b.gone=0}for(const[x,y,f]of C.red||[]){const p=W(x,y),b=G.homes.reduce((a,b)=>Math.hypot(b.c[0]-p[0],b.c[1]-p[1])<Math.hypot(a.c[0]-p[0],a.c[1]-p[1])?b:a);b.line=b.y0+(b.y1-b.y0)*f}
 for(const b of G.homes)if(!(C.red||[]).some(r=>{const p=W(r[0],r[1]);return p[0]>b.x0&&p[0]<b.x1&&p[1]>b.y0&&p[1]<b.y1}))b.line=b.y1+3;
 G.cars.length=0;G.people.length=0;const P=(x,y,o)=>({x,y,r:(C.r||.8)*(.95+.12*R()),k0:R(),st:'walk',sp:1,...o});
 for(const[x,y]of C.dots)G.people.push(P(...W(x,y)));for(const[x,y]of C.dead||[])G.people.push(P(...W(x,y),{st:'swim',w:9}));
 for(const t of G.trains)t.cars.forEach((c,i)=>{const L=G.Z.tL,w=G.Z.tW,S=C.seats[i%C.seats.length];for(const[u,v]of S)G.people.push(P(c.x+c.ux*u*L-c.uy*v*w,c.y+c.uy*u*L+c.ux*v*w,{st:'ride'}))});
 const V=G.craft.slice();G.craft.length=0;for(const q of C.craft){const v=V.find(v=>v.kind===q.kind);V.splice(V.indexOf(v),1);[v.x,v.y]=W(...q.at);v.ux=Math.cos(q.a);v.uy=Math.sin(q.a);v.big=q.big;v.v=0;v.A=W(...q.A);v.B=W(...q.B);v.st='go';v.to='b';v.path=[v.A,v.B];v.show=[];for(let i=0;i<=24;i++){const t=i/24;v.show.push([v.A[0]+(v.B[0]-v.A[0])*t,v.A[1]+(v.B[1]-v.A[1])*t,0,0])}v.riders=Array.from({length:q.n},()=>({}));G.craft.push(v)}
 G.draw();return[document.getElementById('c').toDataURL('image/png'),G.front,G.lines.map(l=>l.len)]}"""
def shoot(M,C,css=176,px=1520,out=1024):
    d='/tmp/stage2';os.makedirs(d,exist_ok=True);css=C.get('css',css);h=open('/home/claude/isl/base/index.html').read().replace('let sharp=3','let sharp=40')
    for a,b in(("shape(x,y,ux,uy,L*.86,L*.44,0,0,INK.heli,a)","shape(x,y,ux,uy,L*.74,L*.285,0,0,INK.heli,a)"),("const f=(1-k)*L*.5;seat(p,x+ux*f,y+uy*f,L*.2)","const f=(1-k)*L*.37;seat(p,x+ux*f,y+uy*f,L*.125)"),("L*1.08,L*.045","L*1.12,L*.04")):
        assert a in h,a;h=h.replace(a,b)
    import re as _r
    h,n=_r.subn(r'const storm=evac\?[^;]*;','const storm=.1;',h);assert n==1
    # nothing about the drawing is changed: only the route lines' end markers can be left out of the picture
    a='for(const[x,y,hot]of trouble)';assert a in h;h=h.replace(a,'for(const[x,y,hot]of [])')
    if not C.get('routes',1):h=h.replace("  drawRoutes();\n","\n")
    open(d+'/index.html','w').write(h);open(d+'/island-data.js','w').write('const MAP='+json.dumps(M)+';')
    with S() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':css,'height':int(css/.62)+2},device_scale_factor=px/css);g.on('pageerror',lambda e:print('ERR',e.message));g.route('**/rpc/**',lambda r:r.abort());g.goto('file://'+d+'/index.html?film');g.wait_for_function("window.G||window.ERR",timeout=60000);e=g.evaluate("window.ERR&&String(ERR.stack||ERR.message||ERR)")
        if e:print('GAME ERR',e[:900])
        u,f,l=g.evaluate(JS,C);b.close()
    im=cv2.imdecode(np.frombuffer(base64.b64decode(u.split(',')[1]),np.uint8),1);H,Wd=im.shape[:2];y=(H-Wd)//2;print('front %',round((f-Y0)/U,1));return cv2.resize(im[y:y+Wd],(out,out),interpolation=cv2.INTER_AREA)
def sheet(O,fn,big=600):
    g=np.full((big+190,(big+30)*len(O)+30,3),232,np.uint8)
    for i,o in enumerate(O):
        for s,x,y in((big,30,20),(140,30,big+35),(84,200,big+62),(58,315,big+75)):
            x+=i*(big+30);R=int(s*.225)*4;k=np.zeros((s*4,s*4),np.uint8);cv2.rectangle(k,(R,0),(s*4-R,s*4),255,-1);cv2.rectangle(k,(0,R),(s*4,s*4-R),255,-1);[cv2.circle(k,(a,b),R,255,-1) for a in(R,s*4-R) for b in(R,s*4-R)];k=cv2.resize(k,(s,s),interpolation=cv2.INTER_AREA)[...,None]/255.;t=cv2.resize(o,(s,s),interpolation=cv2.INTER_AREA);g[y:y+s,x:x+s]=(t*k+g[y:y+s,x:x+s]*(1-k)).astype(np.uint8)
    cv2.imwrite(fn,g)
SEATS=[[[-.22,.02],[.12,-.06]],[[-.28,.05],[0,-.07],[.28,.04]],[[-.27,-.06],[.03,.06],[.29,-.04]],[[-.12,.05],[.2,-.05]]]
def scene_all():
    M=build([(62,-25),(60,0),(58,18),(55,38),(52,56),(49,74),(46,92),(44,112)],[(x0,a,x1,b) for a,b in((-14,10),(19,36),(45,62),(97,118)) for x0,x1 in((-20,14),(23,60))],
      [('Yellow','#E3AC17',[(-30,80),(0,80),(30,81),(60,83),(90,81),(130,79)],[(12,80)])],[])
    C=dict(left=109.6,rot=.55,routes=0,r=.86,trains=[(0,93,1)],seats=SEATS,red=[(6,27,.42),(36,53,.5)],
      dots=[(18.5,22),(18.2,29.5),(4,39.6),(10,41.8),(18.6,37),(25,40.6),(31,41.6),(37,40),(43.5,41.5),(49.5,40),(18.4,48),(18.6,55.5),(4,66),(10.5,68),(25,66.2),(31.5,68),(37.5,66),(43,68.2),(48.5,66),(47,72),(49,58.5),(49.5,51.5),(54,56),(53.2,62.5),(19,64),(6,73.5),(53,45),(53,33),(54.5,25)],
      dead=[(17,8.5),(37,6),(52,10.5)],
      craft=[dict(kind='boat',at=(76,57),a=.05,big=1.5,A=(56,56),B=(116,60),n=8),dict(kind='heli',at=(74,30),a=-.38,big=1.12,A=(50,40),B=(118,12),n=3)])
    return M,C
def scene_bold():
    M=build([(56,-25),(55,0),(53,18),(51,38),(49,56),(47,74),(45,92),(44,112)],[(x0,a,x1,b) for a,b in((-14,12),(27,58),(101,130)) for x0,x1 in((-30,6),(20,60))],
      [('Yellow','#E3AC17',[(-30,79),(0,79),(30,80),(60,82),(90,80),(130,78)],[(-20,79)])],[])
    C=dict(css=118,left=109.6,rot=.5,routes=0,r=.9,trains=[(0,90,1)],seats=SEATS,red=[(35,42,.5)],
      dots=[(12.6,31),(13.4,40.5),(12.6,50),(4,18.5),(13,20.5),(23,18.8),(33,20.6),(42.5,18.6),(3,64.5),(13,62.5),(22.5,65),(32,63.8),(41,65.4),(47.5,58),(46.5,30),(49,49.5),(48.6,39.6)],
      dead=[(20,8.5),(43,6.5)],
      craft=[dict(kind='boat',at=(75,59),a=.05,big=1.3,A=(54,56),B=(116,60),n=8),dict(kind='heli',at=(75,29),a=-.36,big=.95,A=(50,40),B=(118,12),n=3)])
    return M,C
def scene_bridge():
    M=build([(-40,-25),(-41,30),(-40,70),(-41,112)],[(-90,0,-70,20)],[('Yellow','#E3AC17',[(-30,170),(130,170)],[(20,170)])],[((-14,102),(114,-2),5.1)])
    random.seed(5);A=math.atan2(-104,128);P=[];t=0
    while len(P)<40 and t<60000:
        t+=1;u=random.uniform(-72,72);v=random.uniform(-9.6,9.6)
        if all(math.hypot(u-a,v-b)>7.6 for a,b in P):P.append((u,v))
    C=dict(left=109.6,rot=.5,routes=0,r=1.12,trains=[],seats=SEATS,dots=[(50+u*math.cos(A)-v*math.sin(A),50+u*math.sin(A)+v*math.cos(A)) for u,v in P],dead=[(30,9),(52,5),(15,26)],
      craft=[dict(kind='boat',at=(74,79),a=-.35,big=1.35,A=(56,90),B=(116,60),n=8)])
    return M,C
if __name__=='__main__':
    O=[]
    for f in[globals()[n] for n in (sys.argv[1:] or ['scene_all','scene_bold','scene_bridge'])]:o=shoot(*f());O.append(o);cv2.imwrite(f'game/{f.__name__}.png',o)
    sheet(O,'game/sheetA.png',820 if len(O)==1 else 600)
