from playwright.sync_api import sync_playwright as S
import sys,cv2
J="""(mode)=>{/* 0 nothing, 1 shelter everyone all game, 2 the all-round player from the other tests */
 const N=G.K.time*24,o=[];if(mode){G.setShelter(true);for(let i=0;i<72;i++)G.step(1/24)}G.startEvac();const pl=()=>{const H=G.homes.filter(b=>b.k!=='hospital'&&b.k!=='church');return H.filter(b=>b.hot).length+'of'+H.length+' full '+H.filter(b=>b.n>0).length};
 for(let i=0;i<N;i++){G.step(1/24);G.left=Math.max(0,G.left-1/24);const t=i/24;if(i%(24*G.K.time/10|0)===0)o.push([Math.round(t),G.sickIn(),pl(),G.safe,G.lost].join('|'));if(t>15&&!G.sickIn()&&!G.homes.some(b=>b.n>0&&!b.gone)){o.push('VIRUS GONE at '+Math.round(t));break}
  if(mode>=3&&i%24===0){const T=G.K.time/300,H=G.homes.filter(G.PLG),s=i/24;H.forEach((b,k)=>{const t0=Math.round((6+k*(T>1.5?7:16)));if(s===t0)G.openEarly(b);
   if(mode===4&&[8,16,24,32].includes(s-t0)){const C=[];for(let a=0;a<14;a++)C.push([b.c[0]+(T>1.5?5:8)*Math.cos(a/14*6.283),b.c[1]+(T>1.5?5:8)*Math.sin(a/14*6.283)]);if(G.circle(C)){const load=n=>G.people.filter(p=>p.ord&&p.ord.node===n).length;let m=1e9,B=null;for(const v of G.craft){if(v.st==='sink')continue;const n=v.pick.node,d=Math.hypot(G.NX[n]-b.c[0],G.NY[n]-b.c[1])+load(n)*1.3;if(d<m){m=d;B=['pier',n]}}for(const q of G.stations){if(!q.L.some(z=>z.on))continue;const d=Math.hypot(q.x-b.c[0],q.y-b.c[1])+load(q.node)*1.1;if(d<m){m=d;B=['station',q.node]}}G.sendGroup(G.groups[G.groups.length-1],...B)}}})}if(mode>=2&&i%48===0){for(const b of G.homes)if(b.held&&!b.hot&&!G.PLG(b)&&b.nb.some(q=>q[1].hot))G.release(b,...b.c)}}
 const n=G.leftIn(),k=G.sickIn();G.finish();return 'saved '+Math.round(100*G.safe/G.goal0)+'% (stayed '+(n-k)+', still sick '+k+') sum '+(G.safe+G.lost)+' of '+G.goal0+' neg '+G.homes.filter(b=>b.n<0||b.ail&&b.ail.length>b.n&&!b.gone).length+' '+document.querySelector('#pct').textContent}"""
NY='file:///home/claude/nyc2/out/index.html?film&d=virus'
if len(sys.argv)>2:
    t=open('/home/claude/nyc2/out/index.html').read();a='FRONT=.72';assert t.count(a)==1;open('/home/claude/nyc2/out/t'+sys.argv[2]+'.html','w').write(t.replace(a,'FRONT='+sys.argv[2]));NY='file:///home/claude/nyc2/out/t'+sys.argv[2]+'.html?film&d=virus'
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for l in sys.argv[1].split(','):
        for m in(2,2,3,3,4,4):
            g=b.new_page();g.on('pageerror',lambda e:print('ERR',e.message[:300]));g.route('**/rpc/**',lambda r:r.abort());g.goto(NY if l=='nyc' else f'file:///home/claude/elasticlines/island/index.html?film&level={l}&d=virus');g.wait_for_function('window.G',timeout=60000);print(l,['nothing','shelter all','ahead, doors left alone','opened one by one, no help','opened one by one, crowd sent to nearest ride'][m],'\n    ',g.evaluate(J,m),flush=True);g.close()
