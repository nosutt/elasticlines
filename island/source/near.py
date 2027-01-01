# next to a boat, a helicopter, a train stop or the foot of a bridge means: get on it. UFO beams change colour many times a second. Ferries stay readable on deep water. Both games
import re
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    m=re.search(r'const DOOR=([\d.]+),REACH=([\d.]+);',s);s=s.replace(m.group(0),f'const DOOR={float(m[1])*1.35:.1f},REACH={float(m[2])*1.5:.1f};')
    a="  if(node<0){if(!onLand(x,y))[X,Y]=nearCoast(0,x,y);node=nearNode("
    R(a,"""  /* beside something they can take means take it. The closest one wins */
  if(node<0){b=Math.max(px(46),REACH*.8);const near=(d,k,n,q)=>{if(n>=0&&d<b){b=d;kind=k;node=n;X=NX[n];Y=NY[n];name=q}};for(const v of craft)if(v.st!=='sink')near(Math.min(hyp(NX[v.pick.node]-x,NY[v.pick.node]-y),hyp(v.A[0]-x,v.A[1]-y)),'pier',v.pick.node,v.kind==='boat'?'the ferry':'the helicopter');
   for(const q of stations)if(q.L.some(k=>k.on)&&!(evac&&shutSt(q)))near(hyp(q.x-x,q.y-y),'station',q.node,'the station');
   for(const e of crossings)if(isExit[eb[e]]&&!isH(e)&&!wet[e]&&!(shut[e]&1))near(hyp(NX[ea[e]]-x,NY[ea[e]]-y)*1.5,'crossing',eb[e],'the '+en[e])}
""".replace("&&!isH(e)","" if ny else "&&!isH(e)").replace("   for(const q of stations)if(q.L.some(k=>k.on)&&!(evac&&shutSt(q)))near(hyp(q.x-x,q.y-y),","   if(evac)fields();else{spread(onD,onN,crossings.map(e=>[eb[e],0]),1);rails()}for(const q of stations)if(q.best<1e8&&q.L.some(k=>k.on)&&!(evac&&shutSt(q)))near(hyp(q.x-x,q.y-y)*1.7," if ny else "   for(const q of stations)if(q.L.some(k=>k.on)&&!(evac&&shutSt(q)))near(hyp(q.x-x,q.y-y),")+a)
    i=s.index("if(DID==='ufos'){for(const b of DD.B){const f=b.t/.22");j=s.index("if(f>=1)burst(",i)
    k=s[i:j];assert 'GLOW,1,sd);stamps(0)' in k
    s=s[:i]+"""if(DID==='ufos'){if(!DD.pal)DD.pal=[['#FF2E93','#FFD21F','#22C3E6'],['#8A2BE2','#35E06F','#FF7A1A'],['#FFE600','#FF3B3B','#3D5BFF'],['#16D9C3','#FF5FD2','#B6F22E'],['#FF8C00','#00A8FF','#F21B7F'],['#4BE31A','#9A3CFF','#FFC400'],['#FF4F4F','#1EE0FF','#FFF03A'],['#E01BE0','#00D58A','#FF9A3C']].map(p=>p.map(c=>tint(hex(c))));
   for(const b of DD.B){const f=b.t/.22,sd=hsh(b.x,b.y);if(f<2.5){const X=b.o.x,Y=b.o.y-6,L=hyp(b.x-X,b.y-Y)/2,a=Math.atan2(b.y-Y,b.x-X)+Math.PI/2,N=6,tk_=Math.floor(evT*14+sd*8),P=DD.pal[tk_%8],fade=clamp((2.5-f)*1.6,0,1);
    /* the light runs down the beam in bands, and the whole set of colours changes 14 times a second */
    stamp((X+b.x)/2,(Y+b.y)/2,a,1.5*SZ,L,2,GLOW,1.2*fade,sd);stamps(0);for(let k=0;k<3;k++)stamp((X+b.x)/2+Math.cos(a)*(k-1)*.66*SZ,(Y+b.y)/2+Math.sin(a)*(k-1)*.66*SZ,a,.62*SZ,L*1.04,2,P[(k+tk_)%3],1.1*fade,sd+k*.31+tk_*.13);for(let i=0;i<N;i++){const u=((i+(evT*9)%1)/N);stamp(X+(b.x-X)*u,Y+(b.y-Y)*u,a,.95*SZ,L/N*1.1,3,P[(i+tk_*2)%3],.75*fade*Math.sin(Math.PI*clamp(u,.05,.95)),sd+i*.17)}stamps(1)}"""+s[j:]
    # the ferries and their routes: pale on the deep blue
    R("const c=INK[v.kind],on=sel===v,S=v.show;dashed(S,px(on?4:1.7),c,on?1:.62,px(7),px(5));","const c=INK[v.kind],on=sel===v,S=v.show;dashed(S,px(on?4.4:2),v.kind==='boat'?INK.light:c,on?1:.9,px(7),px(5));")
    R("else{shapes()}body(v,v.x,v.y,v.ux,v.uy,","else{shapes()}if(v.st!=='sink'){const q=v.kind==='boat'?.37:.33;shape(v.x,v.y,v.ux,v.uy,L*(v.kind==='boat'?.9:.74),L*q,v.kind==='boat'?2.1:4.1,0,INK.light,.9);shapes()}body(v,v.x,v.y,v.ux,v.uy,")
    R('Then tap anywhere to send them to that exact spot. They get on any boat, helicopter or train that stops beside them.','Then tap where they should go. Tap next to a boat, a helicopter, a train stop or a bridge and they take it. Tap anywhere else and they wait there.')
    open(F,'w').write(s);print('near',ny)
