from playwright.sync_api import sync_playwright as S
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for d in('fire','nuke'):
        R=[]
        for i in range(5):
            g=b.new_page(viewport={'width':395,'height':700});g.on('pageerror',lambda e:print('ERR',e.message[:200]));g.goto(f'file:///home/claude/levels/site/levels/index.html?film&level=manhattan&d={d}');g.wait_for_function('window.G');g.click('#evacuate')
            R.append(g.evaluate("()=>{const h=document.getElementById('hint').textContent;if(G.DID==='nuke'){return [G.DD.x|0,G.DD.y|0,'at '+(G.DD.t|0)+'s']}let m=1e9,k=0;G.homes.forEach(b=>{const v=G.doom[(b.c[1]|0)*148+((b.c[0]+24)|0)];if(v<m){m=v;k=b}});return [k.c[0]|0,k.c[1]|0,h.slice(0,70)]}"));g.close()
        print(d,*R,sep='\n  ')
    g=b.new_page(viewport={'width':375,'height':620});g.on('pageerror',lambda e:print('ERR',e.message[:200]));g.goto('file:///home/claude/levels/site/levels/index.html?film&level=twins&d=nuke');g.wait_for_function('window.G');g.click('#evacuate');g.evaluate("while(G.left>.2){G.step(1/24);G.left-=1/24}for(let i=0;i<20;i++)G.advance(1/12)");print('end',g.evaluate("[G.over,G.safe+G.lost,G.scoreText().split('\\n')[0]]"));b.close()
