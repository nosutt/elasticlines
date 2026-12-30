from playwright.sync_api import sync_playwright as S
import sys,cv2
B="""([mode,D])=>{/* a player who splits crowds. mode 0 nothing, 1 circles and sends everyone together, 2 sends sick and healthy apart; D seconds per tap */
 G.startEvac();const F=['walk','wait','mill','stand'],BIG=G.K.time>400,N=G.K.time*24;let job=null;const run=()=>{G.step(1/24);G.left=Math.max(0,G.left-1/24)};
 for(let i=0;i<N;i++){run();if(!mode)continue;const t=i/24;
  if(job){if(t<job.at)continue;const g=G.groups.find(q=>!q.go&&(job.k===0&&mode===2?q.ill:true)&&(job.k===1?!q.ill:true));
    if(mode===2){if(job.k===0){if(g){let b=[job.x,job.y],m=-1;for(let k=0;k<16;k++){const x=job.x+14*Math.cos(k*.39),y=job.y+14*Math.sin(k*.39);if(G.onLand(x,y)!==1)continue;const q=30-G.people.filter(p=>!p.sick&&F.includes(p.st)&&Math.hypot(p.x-x,p.y-y)<6).length;if(q>m){m=q;b=[x,y]}}let n=-1,d0=1e9;for(let k=0;k<G.NX.length;k++){const d=Math.hypot(G.NX[k]-b[0],G.NY[k]-b[1]);if(d<d0){d0=d;n=k}}G.sendGroup(g,'spot',n,b[0],b[1])}job.k=1;job.at=t+(g?D:0);continue}}
    for(const q of G.groups.filter(q=>!q.go))G.sendGroup(q,'pier',job.n);job=null;continue}
  if(i%48===0){const P=G.people.filter(p=>!p.grp&&F.includes(p.st)&&G.onLand(p.x,p.y)===1);let c=null,m=5;for(let k=0;k<70;k++){const p=P[Math.random()*P.length|0];if(!p)break;const n=P.filter(q=>!q.sick&&Math.hypot(q.x-p.x,q.y-p.y)<6).length;if(n>m){m=n;c=p}}if(!c)continue;let n=-1,d0=1e9;for(const v of G.craft){if(v.st==='sink')continue;const a=v.pick.node,d=Math.hypot(G.NX[a]-c.x,G.NY[a]-c.y)+1.3*G.people.filter(p=>p.ord&&p.ord.node===a).length;if(d<d0){d0=d;n=a}}
   const C=[];for(let a=0;a<14;a++)C.push([c.x+6*Math.cos(a/14*6.283),c.y+6*Math.sin(a/14*6.283)]);if(n>=0&&G.circle(C))job={x:c.x,y:c.y,n,k:0,at:t+D}}}
 return [Math.round(100*G.safe/G.goal0),G.safe+G.lost+G.leftIn()===G.goal0]}"""
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    def op(l,film='film&',**k):
        g=b.new_context(**k).new_page();g.on('pageerror',lambda e:print('ERR',e.message[:200]));g.route('**/rpc/**',lambda r:r.abort());g.goto('file:///home/claude/nyc2/out/index.html?film&d=virus' if l=='nyc' else f'file:///home/claude/elasticlines/island/index.html?{film}level={l}&d=virus');g.wait_for_function('window.G');return g
    # the real thing with fingers
    g=op('manhattan',viewport={'width':395,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True);g.tap('#evacuate')
    g.evaluate("()=>{while(G.evT<32){G.step(1/24);G.left-=1/24}G.advance(1/12)}");g.wait_for_timeout(3600);g.tap('#circleBtn') if g.query_selector('#circleBtn') else g.get_by_text('Circle a crowd').first.tap()
    q=g.evaluate("""()=>{const F=['walk','wait','mill','stand'],P=G.people.filter(p=>F.includes(p.st)&&G.onLand(p.x,p.y)===1);let c,m=0;for(const p of P){const N=P.filter(q=>Math.hypot(q.x-p.x,q.y-p.y)<8),s=N.filter(q=>q.sick).length,h=N.length-s,v=Math.min(s,h);if(v>m&&p.y>30&&p.y<95){m=v;c=p}}return [c.x,c.y,m]}""")
    print('mixed crowd',q);scr="([x,y])=>{const a=G.world({clientX:0,clientY:0}),b=G.world({clientX:100,clientY:100});return [(x-a[0])/(b[0]-a[0])*100,(y-a[1])/(b[1]-a[1])*100]}"
    import math
    say=lambda:g.evaluate("()=>[...document.querySelectorAll('#say,#toast,[role=status]')].map(e=>e.textContent).join('|')");I=[]
    def shot():g.evaluate("G.advance(1/60)");f=f'/tmp/s{len(I)}.png';g.screenshot(path=f);I.append(cv2.imread(f))
    cd=g.context.new_cdp_session(g);T=lambda t,P:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y} for x,y in P]})
    P=[g.evaluate(scr,[q[0]+8*math.cos(a/16*6.283),q[1]+8*math.sin(a/16*6.283)]) for a in range(17)]
    T('touchStart',[P[0]]);[T('touchMove',[z]) for z in P[1:]];T('touchEnd',[]);g.wait_for_timeout(200)
    st="()=>G.groups.map(g=>[g.ill?'sick':'healthy',g.go,G.people.filter(p=>p.grp===g).length,Math.round(g.x),Math.round(g.y)].join(' '))"
    print(say(),g.evaluate(st));shot()
    def tp(x,y):
        z=g.evaluate(scr,[x,y]);T('touchStart',[z]);T('touchEnd',[]);g.wait_for_timeout(200);print(say(),g.evaluate(st))
    tp(q[0],q[1]);tp(q[0],q[1]);tp(q[0]+14,q[1]-12);shot();tp(q[0]-12,q[1]+16)
    g.evaluate("()=>{for(let i=0;i<24*6;i++){G.step(1/24);G.left-=1/24}}");shot();g.close();cv2.imwrite('/tmp/S.png',cv2.hconcat(I))
    for l in [z for z in sys.argv[1].split(",") if z]:
        for m in([0,1],[1,1],[2,1]):
            R=[]
            for _ in range(2):g=op(l);R.append(g.evaluate(B,m));g.close()
            print(l,['nothing','all together','sick and healthy apart'][m[0]],R,flush=True)
