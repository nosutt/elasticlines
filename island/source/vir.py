from playwright.sync_api import sync_playwright as S
import sys
JS="""()=>{const N=G.K.time*24,o=[];G.startEvac();const h=[];for(let i=0;i<N;i++){G.step(1/24);G.left=Math.max(0,G.left-1/24);if(i%720===719)h.push([Math.round(G.evT),G.safe,G.tally.virus||0,G.tally.sick||0,G.people.filter(p=>p.sick&&!['out','gone','swim'].includes(p.st)).length].join('/'))}return h.join('  ')+' '+JSON.stringify(G.tally)+' sum '+(G.safe+G.lost+G.leftIn())}"""
# does a circle protect? healthy-only circle, held still 35 s; compare healthy people outside it; also circle the green ones
C="""(mode)=>{G.startEvac();const T0=G.K.time>400?50:30;for(let i=0;i<T0*24;i++){G.step(1/24);G.left-=1/24}
 const F=['walk','wait','mill','stand'],well=G.people.filter(p=>!p.sick&&F.includes(p.st)&&G.onLand(p.x,p.y)===1),sick=G.people.filter(p=>p.sick&&F.includes(p.st));
 const set=new Set(),rest=new Set(well);let n=0;for(let k=0;k<60&&n<8;k++){const c=well[Math.random()*well.length|0],R=5;if(sick.some(q=>Math.hypot(q.x-c.x,q.y-c.y)<R+1))continue;const m=well.filter(q=>rest.has(q)&&Math.hypot(q.x-c.x,q.y-c.y)<R*.95);if(m.length<4)continue;n++;for(const q of m){set.add(q);rest.delete(q)}if(mode){const P=[];for(let a=0;a<14;a++)P.push([c.x+R*Math.cos(a/14*6.283),c.y+R*Math.sin(a/14*6.283)]);G.circle(P)}}
 for(let i=0;i<35*24;i++){G.step(1/24);G.left-=1/24}const f=s=>{const a=[...s];return Math.round(100*a.filter(p=>p.sick).length/Math.max(1,a.length))+'% of '+a.length};return 'circled spots '+f(set)+' | others '+f(rest)}"""
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    def op(l):
        g=b.new_page();g.on('pageerror',lambda e:print('ERR',e.message[:200]));g.route('**/rpc/**',lambda r:r.abort());g.goto('file:///home/claude/nyc2/out/index.html?film&d=virus' if l=='nyc' else f'file:///home/claude/elasticlines/island/index.html?film&level={l}&d=virus');g.wait_for_function('window.G');return g
    for l in sys.argv[1].split(','):
        g=op(l);print(l,'t/safe/died/sickleft/sicknow',g.evaluate(JS));g.close()
        for m in(0,1):g=op(l);print('  circle' if m else '  no circle',g.evaluate(C,m),flush=True);g.close()
