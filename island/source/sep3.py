from playwright.sync_api import sync_playwright as S
import sys
B="""([mode,END])=>{/* mode 1: healthy area and sick area. mode 2: same circles, but everyone together to the same area. Until END seconds, then everything healthy goes to boats and trains */
 G.startEvac();const F=['walk','wait','mill','stand'],N=G.K.time*24,run=()=>{G.step(1/24);G.left=Math.max(0,G.left-1/24)},foot=()=>G.people.filter(p=>F.includes(p.st)&&G.onLand(p.x,p.y)===1);
 const near=(x,y)=>{let n=-1,d0=1e9;for(let k=0;k<G.NX.length;k++){if(G.onLand(G.NX[k],G.NY[k])!==1)continue;const d=Math.hypot(G.NX[k]-x,G.NY[k]-y);if(d<d0){d0=d;n=k}}return n};
 const go=(g,a)=>{const n=near(a[0],a[1]);G.sendGroup(g,'spot',n,a[0],a[1])};
 const ring=(x,y,r)=>{const C=[];for(let a=0;a<16;a++)C.push([x+r*Math.cos(a/16*6.283),y+r*Math.sin(a/16*6.283)]);return C};
 let HA=null,SA=null,q=[],kept=null;const all=new Set();
 for(let i=0;i<N;i++){run();const t=i/24;
  if(!HA&&t>12){/* the emptiest corner for the healthy, another far from it for the sick */const P=foot(),T=[];for(let k=0;k<G.NX.length;k++)if(G.onLand(G.NX[k],G.NY[k])===1&&!G.craft.some(v=>v.pick&&Math.hypot(G.NX[v.pick.node]-G.NX[k],G.NY[v.pick.node]-G.NY[k])<9)&&!G.stations.some(s=>Math.hypot(s.x-G.NX[k],s.y-G.NY[k])<6))T.push([P.filter(p=>Math.hypot(p.x-G.NX[k],p.y-G.NY[k])<10).length,G.NX[k],G.NY[k]]);T.sort((a,b)=>a[0]-b[0]);HA=T[0].slice(1);const o=T.filter(a=>Math.hypot(a[1]-HA[0],a[2]-HA[1])>30);SA=(o[0]||T[T.length-1]).slice(1)}
  if(!HA)continue;while(q.length&&q[0][0]<=t){const[,ill]=q.shift(),g=G.groups.find(g=>!g.go&&!!g.ill===ill);if(g){if(!ill)for(const p of G.people)if(p.grp===g)all.add(p);go(g,mode===2||!ill?HA:SA)}}
  if(q.length||i%72)continue;
  if(t<END){const P=foot(),inH=P.filter(p=>Math.hypot(p.x-HA[0],p.y-HA[1])<7);let C=null;
    if(mode===1&&inH.some(p=>p.sick))C=ring(HA[0],HA[1],7);else{let c=null,m=3;for(let k=0;k<60;k++){const p=P[Math.random()*P.length|0];if(!p||p.grp||Math.hypot(p.x-HA[0],p.y-HA[1])<9||Math.hypot(p.x-SA[0],p.y-SA[1])<9)continue;const n=P.filter(q=>!q.grp&&!q.sick&&Math.hypot(q.x-p.x,q.y-p.y)<6).length;if(n>m){m=n;c=p}}if(c)C=ring(c.x,c.y,6)}
    if(C&&G.circle(C))q=[[t+.8,true],[t+1.6,false]]}
  else{if(!kept)kept=[...all].filter(p=>!p.sick&&F.includes(p.st)).length;const P=foot().filter(p=>!p.sick&&!(p.ord&&p.ord.kind!=='spot'));if(!P.length)continue;const c=P[Math.random()*P.length|0];if(!G.circle(ring(c.x,c.y,3)))continue;for(const g of G.groups.filter(g=>!g.go)){let n=-1,k0='pier',d0=1e9;const ld=a=>G.people.filter(p=>p.ord&&p.ord.node===a).length;for(const v of G.craft){if(v.st==='sink')continue;const a=v.pick.node,d=Math.hypot(G.NX[a]-c.x,G.NY[a]-c.y)+1.6*ld(a);if(d<d0){d0=d;n=a;k0='pier'}}for(const s of G.stations){const d=Math.hypot(s.x-c.x,s.y-c.y)+1.2*ld(s.node);if(s.L.some(q=>q.on)&&d<d0){d0=d;n=s.node;k0='station'}}G.sendGroup(g,k0,n)}}}
 return Math.round(100*G.safe/G.goal0)+'% saved, sent healthy '+all.size+', of those caught it '+Math.round(100*[...all].filter(p=>p.sick).length/all.size)+'%, still well when the boats start '+kept}"""
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for l in sys.argv[1].split(','):
        for m in(1,2):
            for _ in range(int(sys.argv[2])):
                g=b.new_page();g.on('pageerror',lambda e:print('ERR',e.message[:200]));g.route('**/rpc/**',lambda r:r.abort());g.goto('file:///home/claude/nyc2/out/index.html?film&d=virus' if l=='nyc' else f'file:///home/claude/elasticlines/island/index.html?film&level={l}&d=virus');g.wait_for_function('window.G')
                print(l,'apart   ' if m==1 else 'together',g.evaluate(B,[m,240 if l=='nyc' else 130]),flush=True);g.close()
