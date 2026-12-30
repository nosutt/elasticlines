import re,sys
exec(open('vir.py').read().split("with S() as p:")[0])
SH="""()=>{G.startEvac();const run=n=>{for(let i=0;i<n*24;i++){G.step(1/24);G.left-=1/24}},s=()=>[G.safe,G.lost,G.tally.virus||0,G.people.filter(p=>p.sick&&!['out','gone','swim'].includes(p.st)).length,G.homes.reduce((a,b)=>a+(b.ail?b.ail.length:0),0)].join('/');run(30);const a=s();G.setShelter(true);run(15);const b=s();run(45);const c=s();G.setShelter(false);run(60);
 const tr=G.trains.flatMap(t=>t.riders).filter(r=>r&&r.st!=='ride').length,cr=G.craft.flatMap(v=>v.riders).filter(r=>r.st!=='fly').length;return [a,b,c,s(),'ghost riders',tr,cr,'neg homes',G.homes.filter(b=>b.n<0).length,'sum',G.safe+G.lost+G.leftIn()].join(' ')}"""
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    def op(l):
        g=b.new_page(viewport={'width':395,'height':760});g.on('pageerror',lambda e:print('ERR',e.message[:200]));g.route('**/rpc/**',lambda r:r.abort());g.goto('file:///home/claude/nyc2/out/index.html?film&d=virus' if l=='nyc' else f'file:///home/claude/elasticlines/island/index.html?film&level={l}&d=virus');g.wait_for_function('window.G');return g
    for l in('manhattan','crescent','twins','nyc'):
        n=3 if l=='nyc' else 6;T={}
        for m in(0,1):
            a=c=d=e=0
            for _ in range(n):
                g=op(l);v=[int(x) for x in re.findall(r'\d+',g.evaluate(C,m))];a+=v[0]*v[1];c+=v[1];d+=v[2]*v[3];e+=v[3];g.close()
            T[m]=(round(a/max(c,1)),c,round(d/max(e,1)))
        g=op(l);r=g.evaluate(JS);g.close();g=op(l);s=g.evaluate(SH)
        print(l,'same spots infected: uncircled',T[0],'circled',T[1],'\n  ',r[-260:],'\n   shelter',s,flush=True);g.close()
    g=op('manhattan');g.evaluate("()=>{G.startEvac();for(let i=0;i<50*24;i++){G.step(1/24);G.left-=1/24}G.advance(1/12)}");g.wait_for_timeout(3700);g.screenshot(path='/tmp/v.png')
