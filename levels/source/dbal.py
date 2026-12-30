import sys
from playwright.sync_api import sync_playwright as S
D=sys.argv[1].split(',');LV=sys.argv[2].split(',')
JS="""(skill)=>{const N=G.K.time*24,out=[];
 if(skill){G.setShelter(true);for(let i=0;i<72;i++)G.step(1/24)}
 G.startEvac();const doomAt=b=>{const d=G.doom[Math.max(0,Math.min(217,b.c[1]|0))*148+((b.c[0]+24)|0)];return G.DID==='flood'?b.y0:G.DID==='waves'?Math.min(d,75+(b.y0-40)*2.6):G.DID==='nuke'?Math.hypot(b.c[0]-G.DD.x,b.c[1]-G.DD.y):d<1e8?d:b.y0};
 const H=G.homes.filter(b=>b.held).sort((a,b)=>doomAt(a)-doomAt(b)),n0=H.length;let k=0;const T=G.DID==='nuke'?135:G.DID==='fire'||G.DID==='waves'?170:200;
 const isBad=(x,y,l)=>G.doom[Math.max(0,Math.min(217,y|0))*148+((x+24)|0)]<=G.evT+l||y<G.front+l*.4;
 for(let i=0;i<N;i++){G.step(1/24);G.left=Math.max(0,G.left-1/24);if(!skill)continue;const s=i/24;
  while(k<n0&&k/n0<s/T){const b=H[k++];if(b.held)G.release(b,...b.c)}
  if(i%96===48){const P=G.people.filter(p=>!p.grp&&(!p.sick||G.evT-p.sick<4)&&['walk','wait','mill'].includes(p.st)&&!isBad(p.x,p.y,2)&&G.onLand(p.x,p.y)===1),sick=G.people.filter(p=>p.sick&&G.evT-p.sick>4);let best=null,m=0;for(const p of P){const n=P.filter(q=>Math.hypot(q.x-p.x,q.y-p.y)<6).length-3*sick.filter(q=>Math.hypot(q.x-p.x,q.y-p.y)<6.5).length;if(n>m){m=n;best=p}}
   if(best&&m>=5){const load=n=>G.people.filter(p=>p.ord&&p.ord.node===n).length;
    let bt=null,bm=1e9;for(const v of G.craft){if(v.st==='sink')continue;const d=Math.hypot(v.A[0]-best.x,v.A[1]-best.y)+load(v.pick.node)*1.5;if(d<bm){bm=d;bt=v}}
    let T0=null,ms=1e9;for(const v of G.craft){if(v.st==='sink')continue;const n=v.pick.node,c=Math.hypot(G.NX[n]-best.x,G.NY[n]-best.y)+load(n)*1.3;if(!isBad(G.NX[n],G.NY[n],10)&&c<ms){ms=c;T0=['pier',n]}}for(const q of G.stations){if(!q.L.some(z=>z.on)||isBad(q.x,q.y,16))continue;const c=Math.hypot(q.x-best.x,q.y-best.y)+load(q.node)*1.1+6;if(c<ms){ms=c;T0=['station',q.node]}}
    if(ms>26&&bt&&load(bt.pick.node)<4){bt.A=bt.kind==='boat'?G.nearCoast(0,best.x,best.y):[best.x,best.y];G.lay(bt);G.send(bt,bt.riders.length?'b':'a');T0=['pier',bt.pick.node]}
    const C=[];for(let a=0;a<12;a++)C.push([best.x+6*Math.cos(a/12*6.283),best.y+6*Math.sin(a/12*6.283)]);if(T0&&G.circle(C))G.sendGroup(G.groups[G.groups.length-1],...T0)}}}
 if(G.DNOW.end){let q=0;while(G.DNOW.end(1/24)&&q++<200);}
 return Math.round(100*G.safe/G.goal0)+'% '+JSON.stringify(G.tally)+' sum '+(G.safe+G.lost+G.leftIn())}"""
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for d in D:
        for l in LV:
            R=[]
            for k in(0,1):
                g=b.new_page();g.on('pageerror',lambda e:print('ERR',e.message[:200]));g.route('**/rpc/**',lambda r:r.abort());g.goto(f'file:///home/claude/levels/site/levels/index.html?film&level={l}&d={d}');g.wait_for_function('window.G');R.append(g.evaluate(JS,k));g.close()
            print(f'{d:8}{l:10} nothing {R[0].split(" ")[0]:5} skilled {R[1].split(" ")[0]:5}',R[1][-9:],flush=True)
