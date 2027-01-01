"""Why nobody can just walk out the land side: a painted mountain range, or an army roadblock. One see-through wash per map, multiplied into the paper.
python3 block.py  -> block/<date>.png + island/daily/<date>-block.webp"""
import sys,math,random,pickle,json,cv2,numpy as np,shapely
from shapely.geometry import Point,LineString,Polygon,box
from shapely.ops import unary_union
import shapely.ops
S=18   # pixels a unit
BR=cv2.imread('/home/claude/elasticlines/island/art/brushes.jpg').astype(np.float32)/127.5-1
def tex(h,w,c,k,ox,oy):
    """his brush grain: c 0 broad wash, 1 mottled, 2 strokes. k how large"""
    Y,X=np.mgrid[0:h,0:w].astype(np.float32);return cv2.remap(BR[...,c],(X/k+ox)%1023,(Y/k+oy)%1023,cv2.INTER_LINEAR)
def noise1(n,rng,oct=5,rough=.55,base=3):
    x=np.linspace(0,1,n);o=np.zeros(n);a=1
    for i in range(oct):
        m=base*2**i;p=np.array([rng.uniform(-1,1) for _ in range(m+2)]);o+=a*np.interp(x*m,np.arange(m+2),p);a*=rough
    return o
def blur(a,s):return cv2.GaussianBlur(a,(0,0),s)
def zig(t,rng,n,amp):
    """a line that turns sharply, the way a loaded brush is pulled down a slope"""
    k=np.cumsum([0]+[rng.uniform(.5,1.5) for _ in range(n)]);k=k/k[-1]*1.4;v=[0]+[(1 if i%2 else -1)*rng.uniform(.35,1)*(.35+k[i+1]) for i in range(n)];return np.interp(t,k,v)*amp
def peak(C,A,x,y,w,h,rng,snow,hue):
    """one mountain with its foot at x,y: two or three flat washes, wet into wet at the bottom, paper left bare for snow"""
    H,W=C.shape[:2];pad=int(w*.12);x0,x1=int(x-w/2-pad),int(x+w/2+pad);y0,y1=int(y-h*1.2),int(y+h*.40);cx0,cx1,cy0,cy1=max(0,x0),min(W,x1),max(0,y0),min(H,y1)
    if cx1-cx0<8 or cy1-cy0<8:return
    ww,hh=x1-x0,y1-y0;R=lambda:rng.uniform(0,900);X=np.arange(ww,dtype=np.float32);u=(X-(x-x0))/(w/2)
    # a skyline with shoulders and lesser summits, never a cone
    top=rng.uniform(-.22,.22);kn=[(-1,0),(top,1),(1,0)]
    for sd in(-1,1):
        q=rng.uniform(.34,.60);a=top+(sd-top)*q;kn+=[(a,rng.uniform(.40,.62)),(a-(sd-top)*.10,rng.uniform(.36,.50) if rng.random()<.55 else (1-q)+.05)]
    kn.sort();prof=np.interp(u,[k[0] for k in kn],[k[1] for k in kn],left=0,right=0).astype(np.float32);prof=blur(prof[None],w*.012)[0]+noise1(ww,rng,6,.60,5)*.050
    yy=(y-y0)-np.arange(hh,dtype=np.float32)[:,None];e=yy/h;g3=tex(hh,ww,1,.42,R(),R());g1=tex(hh,ww,1,1.1,R(),R());g0=tex(hh,ww,0,1.5,R(),R());wb=tex(hh,ww,2,.9,R(),R());d=(prof[None]-e)*h+1.7*g3+1.6*g1
    body=np.clip(d/1.5+.5,0,1);foot=np.clip((e+.26+.13*g0+.06*g1)/.46,0,1)*np.clip((1.06-np.abs(u))/.22+.10*g1,0,1);foot=foot*foot*(3-2*foot);down=np.clip(1-e,0,1.4)[:,0]
    def wash(line,reach,right=1):
        """everything to one side of a line: crisp on the line, gone by reach"""
        s=((X[None]-(x-x0))-line[:,None])*right+1.8*g3+2.2*g1;return np.clip(s/1.6+.5,0,1)*np.clip((reach-s)/(reach*.45),0,1)
    rl=top*w/2+zig(down,rng,rng.randint(4,6),w*.085)+down*w*rng.uniform(.0,.09)
    sh=wash(rl,w*3);sh2=wash(rl+zig(down,rng,6,w*.05)+w*(.015+.07*down),w*.30)*np.clip((1.02-down)/.35,0,1)[:,None]
    fc=0*sh
    for k in range(rng.randint(2,4)):       # strokes of shade in the folds of the bright side, and of the dark one
        sd=-1 if k<2 else 1;q=rng.uniform(.16,.55);b0=top*w/2+sd*q*w*.40;dd=np.clip(down-q*rng.uniform(.9,1.05),0,2);L=rng.uniform(.28,.55);l=b0+sd*dd*w*rng.uniform(.10,.34)+zig(dd,rng,4,w*.035);fc=np.maximum(fc,wash(l,w*rng.uniform(.06,.13)*np.clip(dd/.16,.05,1)[:,None])*np.clip(dd/.12,0,1)[:,None]*np.clip((L-dd)/.16,0,1)[:,None])
    gran=1+.50*g1+.34*g0+.22*g3;lit,dark,low=[np.array(v,np.float32) for v in hue]
    dl=np.clip(.34*gran*(1+.5*wb)*(.75+.5*np.clip(down,0,1))[:,None],.03,1);ds=np.clip((.50*sh*(1-.30*np.clip(down-.25,0,1))[:,None]+.34*sh2+.40*fc*(1-.5*sh))*gran,0,1.5)
    if snow<1:
        n=np.clip((e-(snow+.085*g1+.06*g0+.055*np.sin(X[None]/w*47+R())*np.sin(X[None]/w*19)))/.018,0,1);dl=dl*(1-.95*n);ds=ds*(1-.62*n)
    gr=np.clip((.44-e+.14*g0)/.50,0,1)*.62*gran
    ink=np.power(lit,dl[...,None])*np.power(dark,(ds*(.45+.55*np.clip((e+.05)/.4,0,1)))[...,None])*np.power(low,gr[...,None])
    m=(body*foot)[...,None];a,b,c,d2=cy0-y0,cy1-y0,cx0-x0,cx1-x0;m=m[a:b,c:d2];ink=ink[a:b,c:d2];Z=C[cy0:cy1,cx0:cx1];C[cy0:cy1,cx0:cx1]=Z*(1-m)+(Z**.10)*ink*m
HUES=dict(warm=([.80,.58,.36],[.40,.50,.72],[.60,.72,.50]),cold=([.70,.72,.74],[.30,.44,.62],[.58,.74,.66]),green=([.68,.74,.40],[.28,.46,.46],[.50,.70,.44]))
def frame(D,pad=10):
    a,b,c,d=D.bounds;return(a-pad,b-pad-6,c+pad,d+pad)
def grid(bb):return int((bb[2]-bb[0])*S),int((bb[3]-bb[1])*S)
def mask(g,bb,W,H):
    m=np.zeros((H,W),np.uint8);t=lambda c:np.round((np.asarray(c)[:,:2]-[bb[0],bb[1]])*S*16).astype(np.int32)
    for q in getattr(g,'geoms',[g]):
        if q.geom_type=='Polygon' and not q.is_empty:cv2.fillPoly(m,[t(q.exterior.coords)]+[t(i.coords) for i in q.interiors],255,shift=4)
    return m
def mountains(home,D,land,south,seed,hue='warm',snow=.72):
    rng=random.Random(seed);bb=frame(D);W,H=grid(bb);C=np.ones((H,W,3),np.float32);ok=D.intersection(land).difference(home.buffer(2.5));L=[]
    # green and brown washes under everything, so the range grows out of the land
    m=blur(mask(ok.buffer(-2.2),bb,W,H).astype(np.float32)/255,S*1.0);t=tex(H,W,0,2.4,100,300);t1=tex(H,W,1,1.6,20,500);k=np.clip(m*1.5-.25+.35*t*m+.12*t1*m,0,1)*(.42+.20*t+.10*t1);C*=np.power(np.array(HUES[hue][2],np.float32),k[...,None])
    a,b,c,d=ok.bounds
    for i in range(9000):
        fill=i>4500
        x,y=rng.uniform(a,c),rng.uniform(b,d);p=Point(x,y);h0=home.distance(p)
        if not ok.contains(p):continue
        edge=min(land.boundary.distance(p),99);far=min(1,h0/16);w=rng.uniform(12,17)*(.62+.50*far);w=min(w,max(4.5,edge*2.6))*(.62 if fill else 1)
        hgt=w*rng.uniform(.46,.62)
        # north of the city a peak stands away from it; south of it the top must not climb over the streets
        if south and h0<hgt*.92+1:continue
        if edge<1.2 or not land.contains(Point(x,y-hgt-.8)) or not land.contains(Point(x-w*.42,y-.3)) or not land.contains(Point(x+w*.42,y-.3)) or any(abs(x-q[0])<(w+q[2])*.29 and abs(y-q[1])<(w+q[2])*.125 for q in L):continue
        L.append((x,y,w,hgt))
    for x,y,w,hgt in sorted(L,key=lambda q:q[1]):peak(C,None,(x-bb[0])*S,(y-bb[1])*S,w*S,hgt*S,rng,snow+rng.uniform(-.05,.08) if w>11 else 2,HUES[hue])
    return C,bb,len(L)

def roadblock(home,D,land,south,seed,snow=0):
    """an army line across the whole neck, shore to shore, seen from above like the cars and trains"""
    rng=random.Random(seed);bb=frame(D);W,H=grid(bb);C=np.ones((H,W,3),np.float32);ok=D.intersection(land)
    T=[tex(H,W,1,.8,30,200),tex(H,W,0,2.2,300,90),tex(H,W,1,.4,500,40)];Y0,X0=np.mgrid[0:H,0:W].astype(np.float32)
    def put(poly,col,dens=.8,grain=.35,soft=.7,keep=.0):
        """a flat touch of paint. keep: how much of what is under it stays visible (the rest was left dry)"""
        q=poly.bounds;a,b=max(0,int((q[0]-bb[0])*S)-8),max(0,int((q[1]-bb[1])*S)-8);c,d=min(W,int((q[2]-bb[0])*S)+9),min(H,int((q[3]-bb[1])*S)+9)
        if c-a<3 or d-b<3:return
        m=np.zeros((d-b,c-a),np.uint8)
        for z in getattr(poly,'geoms',[poly]):
            if z.geom_type=='Polygon':cv2.fillPoly(m,[np.round(((np.asarray(z.exterior.coords)-[bb[0],bb[1]])*S-[a,b])*16).astype(np.int32)],255,cv2.LINE_AA,4)
        f=blur(m.astype(np.float32)/255,soft*1.7);sl=(slice(b,d),slice(a,c));f=np.clip((f-.5+.20*T[2][sl]+.14*T[0][sl])*3+.5,0,1);inn=blur(f,5);dn=np.clip(dens*(1+grain*(T[0][sl]+.7*T[1][sl]))*(1.22-.38*inn),0,1.6)
        Z=C[sl];C[sl]=(Z*(1-f[...,None])+(Z**keep)*f[...,None])*np.power(np.array(col,np.float32),(dn*f)[...,None])
    rect=lambda x,y,ux,uy,l,w,o=0,p=0:Polygon([(x+ux*(o+a)-uy*(p+b),y+uy*(o+a)+ux*(p+b)) for a,b in((-l/2,-w/2),(l/2,-w/2),(l/2,w/2),(-l/2,w/2))])
    def iso(r,step,inset=0.,j=0):
        """points along the line r away from the city, with the way the line runs and the way to the city"""
        g=home.buffer(r,quad_segs=24).boundary.intersection(ok.buffer(-inset) if inset else ok.buffer(.6));o=[]
        g=shapely.line_merge(g) if g.geom_type=='MultiLineString' else g
        for l in getattr(g,'geoms',[g]):
            if l.geom_type!='LineString' or l.length<step*.8:continue
            n=max(1,round(l.length/step));
            for i in range(n):
                t=(i+.5)*l.length/n+rng.uniform(-j,j);a,b=l.interpolate(max(0,t-.6)),l.interpolate(min(l.length,t+.6));m=math.hypot(b.x-a.x,b.y-a.y) or 1;ux,uy=(b.x-a.x)/m,(b.y-a.y)/m;p=l.interpolate(t);q=shapely.ops.nearest_points(home,p)[0];fx,fy=q.x-p.x,q.y-p.y;k=math.hypot(fx,fy) or 1;o.append((p.x,p.y,ux,uy,fx/k,fy/k))
        return o
    GREY=[.62,.68,.74];RED=[.86,.22,.20];OL=[.52,.58,.34];OL2=[.34,.42,.26];SAND=[.80,.68,.46];INKC=[.25,.27,.32]
    # trodden ground
    m=blur(mask(ok.intersection(home.buffer(21)).difference(home.buffer(2.2)).buffer(-.8),bb,W,H).astype(np.float32)/255,S*.8);C*=np.power(np.array([.72,.66,.50],np.float32),(np.clip(m*(1+.5*T[1]+.35*T[0])-.15,0,1)*.42)[...,None])
    # wire: one long loop after another
    P=[]
    for x,y,ux,uy,fx,fy in iso(5.6,.22):
        k=len(P)*.62;P.append((x+.62*math.cos(k)*ux+.62*math.sin(k)*fx,y+.62*math.cos(k)*uy+.62*math.sin(k)*fy))
    for i in range(0,len(P)-1,14):
        q=P[i:i+15]
        if len(q)>2 and max(math.dist(a,b) for a,b in zip(q,q[1:]))<2:put(LineString(q).buffer(.085),INKC,.75,.3,.35,1)
    # concrete blocks, every third one painted red and white
    for i,(x,y,ux,uy,fx,fy) in enumerate(iso(3.4,2.5)):
        a=rng.uniform(-.10,.10);ux,uy=ux-uy*a,uy+ux*a;put(rect(x,y,ux,uy,2.15,.95),GREY,.75,.3,.5)
        if i%3==1:
            for k in(-.72,0,.72):put(rect(x,y,ux,uy,.34,.9,k),RED,1,.25,.4,.3)
        else:put(rect(x,y,ux,uy,2.0,.26),GREY,.5,.3,.5,1)
    used=[];TK=[]
    free=lambda p,r:all(math.hypot(p[0]-q[0],p[1]-q[1])>r+q[2] for q in used)
    def tank(x,y,fx,fy):
        ux,uy=fx,fy
        for s in(-1,1):
            put(rect(x,y,ux,uy,4.3,.86,0,s*1.18),OL2,1.05,.3,.5)
            for k in np.arange(-1.8,1.9,.6):put(rect(x,y,ux,uy,.20,.8,k,s*1.18),INKC,.45,.3,.35,1)
        put(rect(x,y,ux,uy,3.7,1.75),OL,1.0,.4,.5);put(Point(x-ux*.25,y-uy*.25).buffer(.88),OL2,.85,.35,.5,.25);put(rect(x,y,ux,uy,2.9,.30,1.9),OL2,1.15,.2,.4,.2);put(Point(x-ux*.45+uy*.25,y-uy*.45-ux*.25).buffer(.30),INKC,.5,.2,.4,1)
    def truck(x,y,ux,uy):
        put(rect(x,y,ux,uy,3.1,1.75,-.75),OL,.85,.4,.5);put(rect(x,y,ux,uy,1.15,1.6,1.55),OL2,.95,.3,.5);put(rect(x,y,ux,uy,.34,1.25,1.72),[.62,.78,.84],.8,.2,.4,0)
        for k in(-1.7,-.75,.2):put(rect(x,y,ux,uy,.13,1.7,k),OL2,.55,.3,.35,1)
    def tent(x,y,ux,uy):
        a=rect(x,y,ux,uy,3.4,1.25,0,-.62);b=rect(x,y,ux,uy,3.4,1.25,0,.62);put(a,SAND,.55,.35,.5);put(b,SAND,1.15,.35,.5);put(rect(x,y,ux,uy,.5,1.0,1.45,.45),INKC,.55,.3,.4,1)
    for r,step,kind,ins in((9.2,8.5,'tank',2.3),(14.4,7.0,'truck',2.2),(19.0,6.2,'tent',2.4)):
        for x,y,ux,uy,fx,fy in iso(r,step,ins,.8):
            if not free((x,y),2.5) or not ok.contains(Point(x,y).buffer(2)):continue
            used.append((x,y,2.5));a=rng.uniform(-.22,.22);vx,vy=(fx,fy) if kind=='tank' else (ux,uy) if rng.random()<.75 else (-ux,-uy);vx,vy=vx-vy*a,vy+vx*a;m=math.hypot(vx,vy)
            if kind=='tank':TK.append((x,y,vx/m,vy/m))
            dict(tank=tank,truck=truck,tent=tent)[kind](x,y,vx/m,vy/m)
    # sandbags in front of the tanks, and a few soldiers
    for x,y,fx,fy in TK:
        ux,uy=-fy,fx;x+=fx*3.3;y+=fy*3.3;used.append((x,y,2.0))
        for k in(-4,-3,-2,2,3,4):
            a=k*.33;put(Point(x+ux*math.sin(a)*1.9-fx*(1-math.cos(a))*1.9,y+uy*math.sin(a)*1.9-fy*(1-math.cos(a))*1.9).buffer(.36),SAND,1.05,.35,.4)
    for x,y,ux,uy,fx,fy in iso(7.6,2.3,1.2,.9)+iso(12,4,1.5,1.6):
        if free((x,y),.1) and rng.random()<.8:put(Point(x,y).buffer(.40),[.30,.40,.22],1.2,.25,.4,.2)
    return C,bb,len(used)

FLAT={'2026-12-31'}   # river plain: no mountains there, so the army
def pick(d,k=''):
    """his rules: fire gets a live fire, the kraken gets the army. Water does not come over a mountain, and a virus gets a quarantine line"""
    return None if d=='fire' else roadblock if d in('kraken','flood','waves','virus') or k in FLAT else mountains
SAY={None:'The land side is on fire.',roadblock:'The army has closed the land side.',mountains:'Mountains close off the land side.'}
def neck(home,D,land):
    """where a live fire burns, when that is what stands in the way"""
    q=D.intersection(land).intersection(home.buffer(21)).difference(home.buffer(2.2)).buffer(-.6).simplify(.35);return [np.round(np.array(z.exterior.coords),1).tolist() for z in getattr(q,'geoms',[q]) if z.area>12]
def save(C,bb,name):
    f='/home/claude/elasticlines/island/daily/'+name;cv2.imwrite(f,(np.clip(C,0,1)[...,::-1]*255).round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90]);import os;print(name,C.shape,os.path.getsize(f)//1024,'KB');return dict(img='daily/'+name,box=[round(bb[0],3),round(bb[1],3),round(bb[0]+C.shape[1]/S,3),round(bb[1]+C.shape[0]/S,3)])
if __name__=='__main__':
    from daily import prepare
    from isl import days
    F=dict(pickle.load(open('fourteen.pkl','rb')))
    for k,d,m in days():
        p=pickle.load(open('twin_p.pkl','rb')) if k=='2026-12-31' else prepare(F[k])
        if p['D'].is_empty:continue
        f=pick(d['d'],k);L=d['level'];L['block']=dict(kind={None:'fire',roadblock:'army',mountains:'mountains'}[f],neck=neck(p['home'],p['D'],p['tot']))
        if f:C,bb,n=f(p['home'],p['D'],p['tot'],p['south'],3,**({'hue':'cold'} if f is mountains and abs(d['lat'])>48 else {}));L['block'].update(save(C,bb,k+'-block.webp'))
        h=L['help']
        for z in SAY.values():h=h.replace(' '+z,'').replace(' The danger in a flood comes from where it joins the land.','')
        L['help']=h.replace('and two bridges.','and two bridges. '+SAY[f],1);o='/home/claude/elasticlines/island/daily/'+k+'.js';t=open(o).read();i=len('window.DAILY=');_,j=json.JSONDecoder().raw_decode(t[i:]);open(o,'w').write(t[:i]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+t[i+j:]);print(k,d['d'],L['short'],L['block']['kind'])
    t=open('/home/claude/elasticlines/island/sandyhook.js').read();m=json.loads(t[t.index('=')+1:].rstrip().rstrip(';'));land=Polygon(m['land'][0]['p']).buffer(0);y=max(q[1] for b in m['blocks'] for q in b['p'])+2.6;city=land.intersection(box(-99,-99,199,y));city=max(getattr(city,'geoms',[city]),key=lambda q:q.area);D=land.intersection(box(-99,y,199,y+34));C,bb,n=roadblock(city,D,land,True,3);json.dump(dict(save(C,bb,'sandyhook-block.webp'),kind='army',neck=neck(city,D,land)),open('/home/claude/isl/hook_block.json','w'))
