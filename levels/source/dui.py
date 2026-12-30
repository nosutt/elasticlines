from playwright.sync_api import sync_playwright as S
import http.server,threading,functools,cv2
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8125),functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/levels/site'));threading.Thread(target=sv.serve_forever,daemon=True).start()
U='http://127.0.0.1:8125/levels/'
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':375,'height':620},device_scale_factor=2,has_touch=True,is_mobile=True);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e.message));rp=[];g.route('**/rpc/**',lambda r:(rp.append(1),r.abort()))
    g.goto(U);g.wait_for_function('window.G');g.tap('#go');print('picker says',g.inner_text('#pick'),'score calls',len(rp));g.tap('#pick');g.wait_for_timeout(200);g.screenshot(path='/tmp/v1.png');rp.clear()
    print('overflow',g.evaluate("[...document.querySelectorAll('#low button')].filter(b=>b.offsetWidth&&b.scrollWidth>b.clientWidth+1).map(b=>b.textContent)"))
    with g.expect_navigation():g.tap('#dangers button:nth-child(7)')
    g.wait_for_function('window.G');print(g.title(),len(rp));g.wait_for_timeout(200);g.screenshot(path='/tmp/v2.png');g.tap('#go');g.tap('#evacuate');g.wait_for_timeout(200);print('picker hidden',not g.is_visible('#pick'))
    g.evaluate("while(G.left>.3){G.step(1/24);G.left-=1/24}for(let i=0;i<18;i++)G.advance(1/12)");g.screenshot(path='/tmp/v3.png');g.evaluate("for(let i=0;i<30;i++)G.advance(1/12)");g.wait_for_timeout(300);g.screenshot(path='/tmp/v4.png');print(g.evaluate("G.scoreText()").split('\n')[0],g.evaluate("[G.safe+G.lost,G.over]"))
    g.goto(U+'?film&level=manhattan&d=fire');g.wait_for_function('window.G')
    print('fire: arrival times with and without a wall of closed roads',g.evaluate("""()=>{G.startEvac();const m=()=>{const v=G.homes.map(b=>[b.c[1],G.doom[(b.c[1]|0)*148+((b.c[0]+24)|0)]]).filter(q=>q[0]<70).map(q=>q[1]);return Math.round(v.reduce((a,b)=>a+b)/v.length)};for(let i=0;i<240;i++)G.step(1/24);const a=m();for(let e=0;e<G.eL.length;e++){const y=(G.NY[G.ea[e]]+G.NY[G.eb[e]])/2;if(!G.isX(e)&&y>86&&y<98)G.fence('close',e)}return [a,m()]}"""))
    b.close()
cv2.imwrite('/tmp/V.png',cv2.hconcat([cv2.imread(f'/tmp/v{i}.png') for i in(1,2,3,4)]))
