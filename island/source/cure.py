from playwright.sync_api import sync_playwright as S
import sys,cv2
J="""(mode)=>{/* 0 nothing, 1 shelter everyone all game, 2 the all-round player from the other tests */
 const N=G.K.time*24,o=[];if(mode){G.setShelter(true);for(let i=0;i<72;i++)G.step(1/24)}G.startEvac();const pl=()=>{const H=G.homes.filter(b=>b.k!=='hospital'&&b.k!=='church');return H.filter(b=>b.hot).length+'of'+H.length+' full '+H.filter(b=>b.n>0).length};
 for(let i=0;i<N;i++){G.step(1/24);G.left=Math.max(0,G.left-1/24);const t=i/24;if(i%(24*G.K.time/10|0)===0)o.push([Math.round(t),G.sickIn(),pl(),G.safe,G.lost].join('|'));if(t>15&&!G.sickIn()&&!G.homes.some(b=>b.n>0&&!b.gone)){o.push('VIRUS GONE at '+Math.round(t));break}
  if(mode===2&&i%48===0){for(const b of G.homes)if(b.held&&!b.hot&&!G.PLG(b)&&b.nb.some(q=>q[1].hot))G.release(b,...b.c)}}
 const n=G.leftIn(),k=G.sickIn();G.finish();return o.join('  ')+'\\n     saved '+Math.round(100*G.safe/G.goal0)+'% (stayed '+(n-k)+', still sick '+k+') sum '+(G.safe+G.lost)+' of '+G.goal0+' neg '+G.homes.filter(b=>b.n<0||b.ail&&b.ail.length>b.n&&!b.gone).length+' '+document.querySelector('#pct').textContent}"""
NY='file:///home/claude/nyc2/out/index.html?film&d=virus'
if len(sys.argv)>2:
    t=open('/home/claude/nyc2/out/index.html').read();a='FRONT=.72';assert t.count(a)==1;open('/home/claude/nyc2/out/t'+sys.argv[2]+'.html','w').write(t.replace(a,'FRONT='+sys.argv[2]));NY='file:///home/claude/nyc2/out/t'+sys.argv[2]+'.html?film&d=virus'
with S() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    for l in sys.argv[1].split(','):
        for m in(0,1,2):
            g=b.new_page();g.on('pageerror',lambda e:print('ERR',e.message[:300]));g.route('**/rpc/**',lambda r:r.abort());g.goto(NY if l=='nyc' else f'file:///home/claude/elasticlines/island/index.html?film&level={l}&d=virus');g.wait_for_function('window.G',timeout=60000);print(l,['nothing','shelter all','shelter, let healthy out early'][m],'\n    ',g.evaluate(J,m),flush=True);g.close()
