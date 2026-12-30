from playwright.sync_api import sync_playwright as S
import http.server,threading,functools
h=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/levels/site');h.log_message=lambda *a:None
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),h);threading.Thread(target=sv.serve_forever,daemon=True).start()
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    g=b.new_context(viewport={'width':375,'height':620},device_scale_factor=2,has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda e:print('ERR',e.message));rp=[];g.route('**/rpc/**',lambda r:(rp.append(r.request.url),r.abort()))
    g.goto('http://127.0.0.1:8123/levels/');g.wait_for_function('window.G',timeout=90000);print('default',g.title(),len(rp),'score calls')
    g.tap('#go');rp.clear();g.tap('#levels button:nth-child(3)');g.wait_for_url('**level=twins',timeout=20000);g.wait_for_function('window.G',timeout=90000);print(g.title(),g.url[-14:],len(rp),'score calls','beat hidden',g.evaluate("document.getElementById('beat').hidden"))
    g.wait_for_timeout(300);g.screenshot(path='/tmp/u1.png');g.tap('#go')
    print('exits',g.evaluate("G.crossings.map(e=>e)").__len__())
    g.tap('#evacuate');g.wait_for_timeout(300);print('levels hidden',g.evaluate("getComputedStyle(document.getElementById('levels')).display"))
    # a circled crowd on the north island sent to a station and to a bridge
    print(g.evaluate("""()=>{for(let i=0;i<24*12;i++){G.step(1/24);G.left-=1/24}const c=[];for(let a=0;a<12;a++)c.push([52+9*Math.cos(a/12*6.283),70+9*Math.sin(a/12*6.283)]);const ok=G.circle(c),gr=G.groups[G.groups.length-1];if(!ok)return 'none';const n=G.people.filter(p=>p.grp===gr).length;const st=G.stations.find(s=>s.y>130);G.sendGroup(gr,'station',st.node);let cross=0;for(let i=0;i<24*75;i++){G.step(1/24);G.left-=1/24}const P=G.people.filter(p=>p.grp===gr);return {circled:n,stillWalking:P.length,onSouthIsland:P.filter(p=>p.y>103).length,died:G.tally}}"""))
    g.evaluate("G.left=.2;for(let i=0;i<30;i++)G.advance(1/12)");g.wait_for_timeout(500);g.screenshot(path='/tmp/u2.png');print('share',g.evaluate("G.scoreText()").replace('\n',' | '))
    b.close()
import cv2;cv2.imwrite('/tmp/U.png',cv2.hconcat([cv2.imread('/tmp/u1.png'),cv2.imread('/tmp/u2.png')]))
