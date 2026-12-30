from playwright.sync_api import sync_playwright as S
import sys
JS="""()=>{G.startEvac();const R=new Map(),H=new Map();for(let i=0;i<24*420;i++){G.step(1/24);G.left-=1/24;for(const p of G.people)if(p.st==='ride'){if(!R.has(p))R.set(p,i/24)}else R.delete(p);if(i%120===0)for(const t of G.trains){const h=H.get(t)||[];h.push(Math.round(t.u));H.set(t,h.slice(-14))}}
 const C={};for(const[p,t0]of R){const d=i=>0;if(420-t0<100)continue;const t=p.t,k=G.lines.indexOf(t.l);const g=p.goal===0?'0':p.goal?'st y'+Math.round(p.goal.y)+' on:'+p.goal.L.some(q=>q.l===t.l&&q.on)+' bad:'+G.bad(p.goal.x,p.goal.y,4):'none';const key=t.l.n+'#'+G.trains.indexOf(t)+' L'+Math.round(t.l.len)+' v'+t.v.toFixed(1)+' dwell'+t.dwell.toFixed(1)+' wait'+t.wait.toFixed(0)+' lost'+(t.lost||0)+' hist '+H.get(t).join(',');(C[key]=C[key]||{});C[key][g]=(C[key][g]||0)+1}
 return JSON.stringify(C,null,0).replace(/\\},/g,'},\\n')}"""
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']);g=b.new_page();g.route('**/rpc/**',lambda r:r.abort());g.goto('file:///home/claude/nyc2/out/index.html?film&d='+sys.argv[1]);g.wait_for_function('window.G',timeout=90000);print(g.evaluate(JS))
