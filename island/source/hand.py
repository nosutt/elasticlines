from playwright.sync_api import sync_playwright as S
import re
src=open('sep3.py').read();B=re.search(r'B="""(.*?)"""',src,re.S).group(1)
# by hand: small circles drawn round mostly-sick or mostly-healthy clumps, everyone inside goes to one place
B=B.replace("for(const g of G.groups.filter(g=>!g.go))","for(const g of G.groups.filter(g=>!g.go))",1)
a=B.index("let C=null;");b=B.index("else{if(!kept)")
B=B[:a]+"""let C=null,ill=false,best=.5;const R=mode===2?6:4,cand=mode===1&&inH.some(p=>p.sick)?inH.filter(p=>p.sick):P;for(let k=0;k<70;k++){const p=cand[Math.random()*cand.length|0];if(!p)continue;const far=Math.hypot(p.x-HA[0],p.y-HA[1])>9&&Math.hypot(p.x-SA[0],p.y-SA[1])>9;if(cand===P&&(p.grp||!far))continue;const r=cand===P?R:1.6,N=P.filter(q=>Math.hypot(q.x-p.x,q.y-p.y)<r),s=N.filter(q=>q.sick).length,h=N.length-s,v=mode===2?h:cand!==P?9:Math.max(h-5*s,s*.4-2*h);if(v>best){best=v;C=ring(p.x,p.y,r);ill=mode===1&&(cand!==P||s>h)}}
    if(C&&G.circle(C))q=[[t+.8,ill]]}
  """+B[b:]
B=B.replace("g=G.groups.find(g=>!g.go&&!!g.ill===ill)","g=G.groups.find(g=>!g.go)").replace("if(!ill)for(const p of G.people)if(p.grp===g)all.add(p)","if(!ill)for(const p of G.people)if(p.grp===g&&!p.sick)all.add(p)")
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for l in('manhattan','crescent','twins','nyc'):
        for m in(1,2):
            for _ in range(1 if l=='nyc' else 2):
                g=b.new_page();g.on('pageerror',lambda e:print('ERR',e.message[:200]));g.route('**/rpc/**',lambda r:r.abort());g.goto('file:///home/claude/nyc2/out/index.html?film&d=virus' if l=='nyc' else f'file:///home/claude/elasticlines/island/index.html?film&level={l}&d=virus');g.wait_for_function('window.G')
                print(l,'by hand apart' if m==1 else 'mixed',g.evaluate(B,[m,240 if l=='nyc' else 130]),flush=True);g.close()
