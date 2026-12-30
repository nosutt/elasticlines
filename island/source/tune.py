import re,sys,itertools
from concurrent.futures import ProcessPoolExecutor
B=re.search(r'B="""(.*?)"""',open('sep3.py').read(),re.S).group(1)
NO="()=>{G.startEvac();for(let i=0;i<G.K.time*24;i++){G.step(1/24);G.left=Math.max(0,G.left-1/24)}return Math.round(100*G.safe/G.goal0)+'% inf '+(G.tally.virus||0)+'+'+(G.tally.sick||0)}"
src=open('/tmp/tune/index.html').read()
def V(r,inc,c,k,n):
    s=src
    for a,b in(("p.sick>3&&onFoot(p)",f"p.sick>{inc}&&onFoot(p)"),("(BIG?.010:.035)",f"{r}*(p.st==='stand'&&p.grp&&p.grp.go?{k}:1)"),("r=.62*Math.sqrt(i)",f"r={c}*Math.sqrt(i)")):
        assert s.count(a)==1,a;s=s.replace(a,b)
    f=f'/tmp/tune/t{n}.html';open(f,'w').write(s);return f
def job(a):
    from playwright.sync_api import sync_playwright as S
    n,P=a;f=V(*P,n);o=[]
    with S() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
        for l in('manhattan','crescent','twins'):
            for m in(0,1,2):
                R=[]
                for _ in range(1 if m==0 else 2):
                    g=b.new_page();g.route('**/rpc/**',lambda r:r.abort());g.goto(f'file://{f}?film&level={l}&d=virus');g.wait_for_function('window.G',timeout=90000);r=g.evaluate(NO) if m==0 else g.evaluate(B,[m,130]);R.append(r if m==0 else re.sub(r'saved, sent healthy (\d+), of those caught it (\d+%), still.*',r'(\1, \2)',r));g.close()
                o.append(f"{l[:4]} {['none','APART','together'][m]} {' '.join(R)}")
    return P,o
if __name__=='__main__':
    L=eval(sys.argv[1])
    with ProcessPoolExecutor(4) as ex:
        for P,o in ex.map(job,enumerate(L)):print(P,'\n  ','\n   '.join(o),flush=True)
