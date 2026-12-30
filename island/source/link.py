from playwright.sync_api import sync_playwright as S
JS="""(m)=>{const link=G.crossings.slice(-2);if(m)link.forEach(e=>G.fence('nocars',e));G.startEvac();const N=new Set(),X=new Set();let mix=[];for(let i=0;i<24*150;i++){G.step(1/24);G.left-=1/24;if(i==240)for(const p of G.people)if(p.y<96)N.add(p);for(const p of N)if(p.st==='walk'&&p.y>106)X.add(p);if(i%720==0)mix.push(link.map(e=>[G.people.filter(p=>p.st==='walk'&&p.e===e).length,G.cars.filter(c=>c.e===e&&c.st!=='out'&&c.st!=='home').length]))}return JSON.stringify({north:N.size,crossedOnFoot:X.size,onBridges:mix,safe:G.safe,tally:G.tally})}"""
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for m in(0,):
        g=b.new_page();g.goto('file:///home/claude/levels/site/levels/index.html?film&level=twins');g.wait_for_function('window.G');print('no cars on the two bridges' if m else 'as is',g.evaluate(JS,m));g.close()
