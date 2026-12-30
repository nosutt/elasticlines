from playwright.sync_api import sync_playwright as S
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for l in('manhattan','crescent','twins','nyc'):
      u='file:///home/claude/nyc2/out/index.html?film&d=virus' if l=='nyc' else f'file:///home/claude/elasticlines/island/index.html?film&level={l}&d=virus'
      for sh,circ,where in((0,0,'sign'),(1,1,'clock'),(0,1,'sign')):
        g=b.new_context(viewport={'width':395,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda e:print('ERR',e.message[:300]));g.route('**/rpc/**',lambda r:r.abort());g.goto(u);g.wait_for_function('window.G')
        if sh:g.evaluate("()=>{G.setShelter(true);for(let i=0;i<72;i++)G.step(1/24)}")
        g.tap('#evacuate')
        if circ and g.get_attribute('[data-tool=circle]','aria-pressed')!='true':g.tap('[data-tool=circle]')
        g.evaluate("()=>{while(G.evT<50){G.step(1/24);G.left-=1/24}G.advance(1/24)}")
        n=g.evaluate("()=>G.homes.filter(G.PLG).length");hit=0;msg=''
        for i in range(n):
            q=g.evaluate("""([i,w])=>{const b=G.homes.filter(G.PLG)[i],a=G.world({clientX:0,clientY:0}),c=G.world({clientX:100,clientY:100});const X=x=>(x-a[0])/(c[0]-a[0])*100,Y=y=>(y-a[1])/(c[1]-a[1])*100;let x=X(b.c[0]),y=Y(b.c[1]);if(w==='clock'&&b.lab&&!b.lab.hidden){const r=b.lab.getBoundingClientRect();x=r.x+r.width/2;y=r.y+r.height/2}const e=document.elementFromPoint(x,y);return [x,y,!!e&&e.tagName==='CANVAS',b.open]}""",[i,where])
            if not q[2] or q[3]:continue
            g.touchscreen.tap(q[0],q[1]);r=g.evaluate("i=>[G.homes.filter(G.PLG)[i].open,G.groups.length,document.querySelector('#hint').textContent]",i);hit+=r[0]==1;msg=r[2] if r[0] else msg
            if not r[0]:print('   missed',i,[round(v) for v in q[:2]],r)
        d=g.evaluate("""()=>{const H=G.homes.filter(b=>G.PLG(b)&&b.open),n0=H.reduce((a,b)=>a+b.n,0),P=new Set(G.people);for(let i=0;i<24*60;i++){G.step(1/24);G.left-=1/24}return [n0,H.reduce((a,b)=>a+b.n,0),G.safe+G.lost+G.leftIn()===G.goal0]}""");print(l,'shelter' if sh else '','circle on' if circ else '',where,f'opened {hit} of {n}',msg,d,flush=True);g.close()
