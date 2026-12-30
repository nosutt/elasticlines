from playwright.sync_api import sync_playwright as S
import http.server,threading,functools,cv2,re
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
for port,d in((8131,'/home/claude/elasticlines/island'),(8132,'/home/claude/nyc2/out')):
    v=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(http.server.SimpleHTTPRequestHandler,directory=d));threading.Thread(target=v.serve_forever,daemon=True).start()
W=re.compile(r'flood|sea is|water is|fire|virus|kraken|meteor|bomb|nuke|ufo|wave',re.I)
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for port in(8131,8132):
        g=b.new_context(viewport={'width':375,'height':620},device_scale_factor=2,has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda e:print('ERR',e.message[:300]));rp=[];g.route('**/rpc/**',lambda r:(rp.append(r.request.post_data),r.abort()))
        g.goto(f'http://127.0.0.1:{port}/');g.wait_for_function('window.G');g.wait_for_timeout(1500);g.tap('#pick');g.wait_for_timeout(200);g.screenshot(path=f'/tmp/s{port}.png')
        with g.expect_navigation():g.tap('#sur')
        seen=[]
        for i in range(12 if port==8131 else 4):
            g.wait_for_function('window.G',timeout=60000);d=g.evaluate('G.DID');seen.append(d);rp.clear() if i==0 else None
            t=g.title()+g.inner_text('#pick')+g.inner_text('body')+g.evaluate("document.querySelector('#hWays').textContent")
            leak=[m for m in W.findall(re.sub(r'Flood|Two waves|Fire|Virus|Kraken|Meteors|Nuke|UFOs','',g.title()+g.inner_text('#pick')))]
            hw=W.findall(g.evaluate("document.querySelector('#hWays').textContent"))
            if i<3:
                g.tap('#evacuate');g.wait_for_timeout(150);print(d,'| hint:',g.inner_text('#hint'),'| warn:',g.inner_text('#warn').replace('\n',' '),'| leaks:',leak,hw,'| beat hidden')
                if i==0:
                    g.evaluate("while(G.left>.3){G.step(1/24);G.left-=1/24}for(let i=0;i<18;i++)G.advance(1/12)");g.wait_for_timeout(200);print('  ',g.inner_text('#pct'),'|',g.evaluate('G.scoreText()').split('\n')[0],'| saved to',rp[-2:])
            elif leak or hw:print('LEAK',d,leak,hw)
            g.reload()
        print(seen)
    if 1:
        g=b.new_page();g.route('**/rpc/**',lambda r:r.abort());g.goto('http://127.0.0.1:8131/?level=twins&d=surprise');g.wait_for_function('window.G');g.click('#pick')
        with g.expect_navigation():g.click('#maps button:nth-child(2)')
        print('city switch keeps surprise:',g.url)
cv2.imwrite('/tmp/SS.png',cv2.hconcat([cv2.imread('/tmp/s8131.png'),cv2.imread('/tmp/s8132.png')]))
