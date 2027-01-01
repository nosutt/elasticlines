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
    s=s[:i]+"""if(DID==='ufos'){/* the laser: one colour with a darker core. Fourteen times a second the whole beam flips to the next scheme */
   if(!DD.pal)DD.pal=[['#FD8C1F','#E03D1F'],['#35D6F2','#1560E8'],['#FF6FC0','#D3127C'],['#A6EE2E','#1E9E3A'],['#B98BFF','#5A1FD0'],['#FFDF2B','#F08A00'],['#3DF0C0','#00897B'],['#FF7A6B','#C4102E'],['#7FB2FF','#2B2FC8'],['#F58BFF','#A312C9'],['#E4F53A','#6FA800'],['#FFB08A','#E8441A']].map(p=>p.map(c=>hex(c)));
   for(const b of DD.B){const f=b.t/.22,sd=hsh(b.x,b.y);if(f<3){const X=b.o.x,Y=b.o.y-6,L=hyp(b.x-X,b.y-Y)/2,a=Math.atan2(b.y-Y,b.x-X)+Math.PI/2,x=(X+b.x)/2,y=(Y+b.y)/2,C=DD.pal[Math.floor(evT*14+sd*12)%12];stamp(x,y,a,1.15*SZ,L,2,GLOW,1.2,sd);stamps(0);stamp(x,y,a,.95*SZ,L,3,C[0],1.1,sd);stamp(x,y,a,.5*SZ,L,2,C[1],1,sd+.3);stamps(1)}"""+s[j:]
    R("burst(b.x,b.y,b.r*1.15,clamp((b.t-.22)/.58,0,1),sd,11)","burst(b.x,b.y,b.r*2.1,clamp((b.t-.22)/.95,0,1),sd,16)");R("D.B=D.B.filter(b=>b.t<.8)","D.B=D.B.filter(b=>b.t<1.17)")
    # the ferries and their routes: pale on the deep blue
    R("const c=INK[v.kind],on=sel===v,S=v.show;dashed(S,px(on?4:1.7),c,on?1:.62,px(7),px(5));","const c=INK[v.kind],on=sel===v,S=v.show;if(v.kind!=='boat'||on)dashed(S,px(on?4.4:2),v.kind==='boat'?INK.light:c,on?1:.9,px(7),px(5));")
    R("ribbons();for(const v of craft){v.low=","/* a ferry sits on top of its own route */for(const v of craft)if(v.kind==='boat'&&v.st!=='sink'&&sel!==v)dashed(v.show,px(2),INK.light,.9,px(7),px(5));ribbons();for(const v of craft){v.low=")
    R("else{shapes()}body(v,v.x,v.y,v.ux,v.uy,","else{shapes()}if(v.st!=='sink'){const q=v.kind==='boat'?.37:.33;shape(v.x,v.y,v.ux,v.uy,L*(v.kind==='boat'?.9:.74),L*q,v.kind==='boat'?2.1:4.1,0,INK.light,.9);shapes()}body(v,v.x,v.y,v.ux,v.uy,")
    R('Then tap anywhere to send them to that exact spot. They get on any boat, helicopter or train that stops beside them.','Then tap where they should go. Tap next to a boat, a helicopter, a train stop or a bridge and they take it. Tap anywhere else and they wait there.')
    open(F,'w').write(s);print('near',ny)
