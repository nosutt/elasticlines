from playwright.sync_api import sync_playwright as S
import sys
JS="""(calm)=>{if(!calm)G.startEvac();const W=new Map();let out=[];const N=24*(calm?300:420);for(let i=0;i<N;i++){G.step(1/24);if(!calm)G.left-=1/24;for(const t of G.trains){if(t.v<.05&&t.dwell<=0&&!t.lost)W.set(t,(W.get(t)||0)+1/24);else W.set(t,0);t.mx=Math.max(t.mx||0,W.get(t));}}
 const L=[...G.trains].filter(t=>t.mx>25);const st=G.trains.filter(t=>W.get(t)>15).map(t=>{const l=t.l;const ah=l.trains.filter(o=>o!==t).map(o=>{let d=o.u-t.u;if(d<0)d+=2*l.len;return[Math.round(d*10)/10,o.v.toFixed(1),o.dwell.toFixed(0),!!o.lost]}).sort((a,b)=>a[0]-b[0])[0];const X=l.X.filter(x=>{const p=t.u<l.len?{s:t.u,d:1}:{s:2*l.len-t.u,d:-1};const d=(x.s-p.s)*p.d;return d>-1&&d<8}).map(x=>x.lock.by?(x.lock.by===t?'mine':x.lock.by.l.n+' v'+x.lock.by.v.toFixed(1)+' d'+x.lock.by.dwell.toFixed(0)+' W'+Math.round(W.get(x.lock.by))):'free');return l.n+' u'+Math.round(t.u)+'/'+Math.round(l.len)+' '+Math.round(W.get(t))+'s ahead '+ah+' X '+X});return 'stopped over 25s at some time: '+L.length+' of '+G.trains.length+', stopped now: '+st.length}"""
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for n,u in(('new','/home/claude/nyc2/out'),):
        for calm in(0,1):
            g=b.new_page();g.route('**/rpc/**',lambda r:r.abort());g.goto(f'file://{u}/index.html?film');g.wait_for_function('window.G',timeout=90000);print(n,'calm' if calm else 'flood',g.evaluate(JS,calm));g.close()
