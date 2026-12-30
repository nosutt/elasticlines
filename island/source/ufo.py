from playwright.sync_api import sync_playwright as S
import cv2
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']);I=[]
    g=b.new_context(viewport={'width':395,'height':760},device_scale_factor=2).new_page();g.on('pageerror',lambda e:print('ERR',e.message[:300]))
    g.goto('file:///home/claude/levels/site/levels/index.html?film&level=twins&d=ufos');g.wait_for_function('window.G');g.evaluate("G.startEvac()")
    for t in(40,90,170):
        print(g.evaluate("""t=>{const n=()=>G.DD.B.some(b=>b.t>.05&&b.t<.2)&&G.DD.S.some(s=>s.x>20&&s.x<80&&s.y>60&&s.y<150);while(G.evT<t||!n()&&G.evT<t+40){G.step(1/24);G.left-=1/24}G.cam.z=1.5;G.cam.y=110;G.setCam&&G.setCam();G.draw();return [G.evT|0,G.safe,G.lost]}""",t));g.screenshot(path='/tmp/u.png');I.append(cv2.imread('/tmp/u.png')[:1260])
    g.goto('file:///home/claude/levels/site/levels/index.html?film&level=crescent&d=nuke');g.wait_for_function('window.G');g.evaluate("G.startEvac();while(!G.DD.off){G.step(1/24);G.left-=1/24}for(let i=0;i<20;i++){G.step(1/24);G.left-=1/24}G.draw()");g.screenshot(path='/tmp/u.png');I.append(cv2.imread('/tmp/u.png')[:1260])
    cv2.imwrite('/tmp/U.png',cv2.hconcat(I));b.close()
