import sys
from playwright.sync_api import sync_playwright as S
JS="""()=>{G.startEvac();const R=new Map();let worst=0,longR=0,jump=0,turns=0;const P=new Map(),U=new Map();for(let i=0;i<24*G.K.time*.92;i++){G.step(1/24);G.left-=1/24;const t=i/24;for(const p of G.people)if(p.st==='ride'){if(!R.has(p))R.set(p,t);const d=t-R.get(p);if(d>worst)worst=d;if(d>75&&!p.L){p.L=1;longR++}}else R.delete(p);
 for(const q of G.trains){const cs=q.cars,o0=P.get(q),c=!o0||Math.hypot(cs[1].x-o0[0],cs[1].y-o0[1])<Math.hypot(cs[2].x-o0[0],cs[2].y-o0[1])?cs[1]:cs[2],o=P.get(q),u=U.get(q);if(o&&!q.lost&&q.dwell<=0){const d=Math.hypot(c.x-o[0],c.y-o[1]);if(d>1.2&&c.x>8&&c.x<92&&G.onLand(c.x,c.y)<2&&u>12&&Math.abs(u-q.l.len)>12&&u<2*q.l.len-12)jump++}P.set(q,[c.x,c.y]);U.set(q,q.u)}}
 return 'longest ride '+worst.toFixed(0)+'s, stuck over 75s: '+longR+', jumps '+jump+', saved '+Math.round(100*G.safe/G.goal0)+'%, by train '+(G.tally.train||0)}"""
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for l in sys.argv[1].split(','):
        for d in sys.argv[2].split(','):
            g=b.new_page();g.on('pageerror',lambda e:print('ERR',e.message[:200]));g.route('**/rpc/**',lambda r:r.abort());g.goto('file:///home/claude/nyc2/out/index.html?film&d='+d if l=='nyc' else f'file:///home/claude/elasticlines/island/index.html?film&level={l}&d={d}');g.wait_for_function('window.G',timeout=90000);print(f'{l:9} {d:8}',g.evaluate(JS),flush=True);g.close()
