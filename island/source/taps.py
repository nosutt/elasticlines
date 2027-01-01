# circles: a new colour every time, never white. Taps: anywhere on a boat or helicopter, its dock, or the water beside it means that boat. Both games, runs last
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    R("const GCOL=['#F27A12','#E23F96','#12A4C6','#2BAE4A','#F2C200','#FFFFFF'].map(hex),","const GCOL=['#F27A12','#12A4C6','#E23F96','#F2C200','#7B3FC4','#2BAE4A','#2450D8','#9A5A1C'].map(hex),")
    R("function circle(P){","/* the colour after the last one. If they are all out there, the one that has been out the longest */\nlet lastC=-1;const freeC=()=>{const u=new Map();for(const g of groups)u.set(g.c,Math.max(u.get(g.c)??-1,g.t));for(let i=1;i<=GCOL.length;i++){const k=(lastC+i)%GCOL.length;if(!u.has(k))return k}let b=1e9,r=0;for(const[k,t]of u)if(k!==lastC&&t<b){b=t;r=k}return r};\nfunction circle(P){")
    R("const used=new Set(groups.map(g=>g.c));let k=0;while(k<GCOL.length-1&&used.has(k))k++;const g={c:k,","const k=freeC();lastC=k;const g={c:k,")
    R("const nextInk=()=>{const u=new Set(groups.map(g=>g.c));let k=0;while(k<GCOL.length-1&&u.has(k))k++;return GCOL[k]};","const nextInk=()=>GCOL[freeC()];")
    a=s.index("let kind='spot',node=-1,name='that spot',b=px(13),X=x,Y=y;");z=s.index("\n",a)
    s=s[:a]+"""let kind='spot',node=-1,name='that spot',b=1e9,X=x,Y=y;const wat=!onLand(x,y);for(const v of craft){if(v.st==='sink')continue;const L=Z[v.kind]/2,t=clamp((x-v.x)*v.ux+(y-v.y)*v.uy,-L,L),boat=v.kind==='boat',d1=hyp(v.x+v.ux*t-x,v.y+v.uy*t-y)-(boat?px(13):px(12)),d2=hyp(v.A[0]-x,v.A[1]-y)-(boat?wat?px(46):px(17):px(15)),d=Math.min(d1,d2);if(d<0&&d<b){b=d;kind='pier';node=v.pick.node;X=NX[node];Y=NY[node];name=boat?'the ferry':'the helicopter'}}
  /* but right on a station or a bridge means the station or the bridge */
  if(node>=0&&stations.some(s=>hyp(s.x-x,s.y-y)<px(8)))node=-1,kind='spot';else if(node>=0&&wat&&nearEdge(x,y,px(6),isX)&&!craft.some(v=>v.st!=='sink'&&hyp(v.x-x,v.y-y)<px(14)||hyp(v.A[0]-x,v.A[1]-y)<px(14)))node=-1,kind='spot';if(node<0)X=x,Y=y,name='that spot';"""+s[z:]
    open(F,'w').write(s);print('taps',ny)
