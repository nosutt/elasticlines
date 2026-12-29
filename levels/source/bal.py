import sys,re
sys.path.insert(0,'/home/claude/isl')
from playwright.sync_api import sync_playwright as S
JS=re.search(r'JS="""(.*?)"""',open('/home/claude/isl/noah.py').read(),re.S).group(1)
NONE="()=>{G.startEvac();for(let i=0;i<24*G.K.time;i++){G.step(1/24);G.left-=1/24}return Math.round(100*G.safe/G.goal0)+'% '+JSON.stringify(G.tally)}"
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for n,y in(('crescent',(44,157)),):
        def run(js,*a):
            g=b.new_page();g.on('pageerror',lambda e:print('ERR',e.message));g.route('**/rpc/**',lambda r:r.abort());g.goto(f'file:///home/claude/levels/site/levels/index.html?film&level={n}');g.wait_for_function('window.G');r=g.evaluate(js,*a);g.close();return r
        print(n,'nothing',run(NONE),flush=True)
        for c in(0,1):print(n,'plan'+(' + circling' if c else ''),run(JS,[*y,c,55,120]),flush=True)
    b.close()
