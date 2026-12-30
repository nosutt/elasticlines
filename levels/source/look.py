from playwright.sync_api import sync_playwright as S
import cv2
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for n in('crescent','twins','manhattan'):
        g=b.new_context(viewport={'width':395,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda e:print('ERR',n,e.message));g.route('**/rpc/**',lambda r:r.abort())
        g.goto(f'file:///home/claude/levels/site/levels/index.html?film&level={n}');g.wait_for_function('window.G||window.ERR',timeout=90000);print(n,g.evaluate('window.ERR||"ok"'))
        g.evaluate("for(let i=0;i<120;i++)G.step(1/24);G.advance(1/12)");g.wait_for_timeout(200);g.screenshot(path=f'/tmp/l_{n}0.png')
        g.tap('#evacuate');g.evaluate("for(let i=0;i<24*105;i++){G.step(1/24);G.left-=1/24};G.advance(1/12)");g.wait_for_timeout(3800);g.screenshot(path=f'/tmp/l_{n}1.png');print(g.inner_text('#hint'))
    b.close()
cv2.imwrite('/tmp/L.png',cv2.hconcat([cv2.imread(f'/tmp/l_{n}{k}.png') for n in('crescent','twins') for k in(0,1)]))
