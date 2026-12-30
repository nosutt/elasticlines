from playwright.sync_api import sync_playwright as S
import cv2,sys
D=sys.argv[1].split(',');L=(sys.argv[2] if len(sys.argv)>2 else 'manhattan').split(',')
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']);I=[]
    for i,d in enumerate(D):
        l=L[i%len(L)];g=b.new_context(viewport={'width':395,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda e:print('ERR',d,e.message[:300]));g.route('**/rpc/**',lambda r:r.abort())
        g.goto(f'file:///home/claude/levels/site/levels/index.html?film&level={l}&d={d}');g.wait_for_function('window.G||window.ERR',timeout=90000);e=g.evaluate('window.ERR')
        if e:print(d,e[:600]);continue
        g.tap('#evacuate')
        for t in(60,150):
            r=g.evaluate("t=>{while(G.evT<t){G.step(1/24);G.left-=1/24}G.advance(1/12);return [G.safe,G.lost]}",t);g.wait_for_timeout(3700 if t==60 else 150);f=f'/tmp/d_{d}{t}.png';g.screenshot(path=f);I.append(cv2.imread(f)[:1180]);print(d,l,t,'safe',r[0],'lost',r[1])
    b.close()
n=4;R=[cv2.hconcat(I[i:i+n]) for i in range(0,len(I)-len(I)%n,n)];cv2.imwrite('/tmp/D.png',cv2.resize(cv2.vconcat(R),None,fx=.75,fy=.75,interpolation=3))
