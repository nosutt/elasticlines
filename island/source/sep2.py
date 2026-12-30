from playwright.sync_api import sync_playwright as S
import sys,cv2
B="""([mode,D])=>{/* a player who splits crowds. mode 0 nothing, 1 circles and sends everyone together, 2 sends sick and healthy apart; D seconds per tap */
 G.startEvac();const F=['walk','wait','mill','stand'],BIG=G.K.time>400,N=G.K.time*24;let job=null;const L=[],W=[0,0];const run=()=>{G.step(1/24);G.left=Math.max(0,G.left-1/24)};
 for(let i=0;i<N;i++){run();if(!mode)continue;const t=i/24;
  if(job){if(t<job.at)continue;const g=G.groups.find(q=>!q.go&&(job.k===0&&mode===2?q.ill:true)&&(job.k===1?!q.ill:true));
    if(mode===2){if(job.k===0){if(g){let b=[job.x,job.y],m=-1;for(let k=0;k<16;k++){const x=job.x+14*Math.cos(k*.39),y=job.y+14*Math.sin(k*.39);if(G.onLand(x,y)!==1)continue;const q=30-G.people.filter(p=>!p.sick&&F.includes(p.st)&&Math.hypot(p.x-x,p.y-y)<6).length;if(q>m){m=q;b=[x,y]}}let n=-1,d0=1e9;for(let k=0;k<G.NX.length;k++){const d=Math.hypot(G.NX[k]-b[0],G.NY[k]-b[1]);if(d<d0){d0=d;n=k}}G.sendGroup(g,'spot',n,b[0],b[1])}job.k=1;job.at=t+(g?D:0);continue}}
    for(const q of G.groups.filter(q=>!q.go)){const M=G.people.filter(p=>p.grp===q);if(mode===2||1){L.push([t,M.filter(p=>!p.sick)]);W[0]+=job.h;W[1]+=job.H.filter(p=>p.sick).length}G.sendGroup(q,'pier',job.n)}job=null;continue}
  if(i%96===0){const P=G.people.filter(p=>!p.grp&&F.includes(p.st)&&G.onLand(p.x,p.y)===1);let c=null,m=5;for(let k=0;k<70;k++){const p=P[Math.random()*P.length|0];if(!p)break;const n=P.filter(q=>!q.sick&&Math.hypot(q.x-p.x,q.y-p.y)<6).length;if(n>m){m=n;c=p}}if(!c)continue;let n=-1,d0=1e9;for(const v of G.craft){if(v.st==='sink')continue;const a=v.pick.node,d=Math.hypot(G.NX[a]-c.x,G.NY[a]-c.y)+1.3*G.people.filter(p=>p.ord&&p.ord.node===a).length;if(d<d0){d0=d;n=a}}
   const C=[];for(let a=0;a<14;a++)C.push([c.x+6*Math.cos(a/14*6.283),c.y+6*Math.sin(a/14*6.283)]);if(n>=0&&G.circle(C)){const H=G.people.filter(p=>p.grp&&!p.grp.go&&!p.sick);job={x:c.x,y:c.y,n,k:0,at:t+D,H,h:H.length}}}}
 const A=L.flatMap(q=>q[1]);return [Math.round(100*G.safe/G.goal0),'caught while waiting for tap '+W[1]+'/'+W[0],'caught after '+A.filter(p=>p.sick).length+'/'+A.length,G.safe+G.lost+G.leftIn()===G.goal0]}"""
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    def op(l,film='film&',**k):
        g=b.new_context(**k).new_page();g.on('pageerror',lambda e:print('ERR',e.message[:200]));g.route('**/rpc/**',lambda r:r.abort());g.goto('file:///home/claude/nyc2/out/index.html?film&d=virus' if l=='nyc' else f'file:///home/claude/elasticlines/island/index.html?{film}level={l}&d=virus');g.wait_for_function('window.G');return g
    for l in sys.argv[1].split(','):
        for m in([0,1],[1,1],[2,1]):
            R=[]
            for _ in range(3):g=op(l);R.append(g.evaluate(B,m));g.close()
            print(l,['nothing','all together','sick and healthy apart'][m[0]],*R,sep='\n   ',flush=True)
