"""Manhattan below 59th Street: the same game on the simplified real map."""
import re
c=open('/home/claude/isl/core.js').read();d=open('/home/claude/isl/draw.js').read();h=open('/home/claude/isl/base/index.html').read();h=h[:h.index('<script src="island-data.js">')]
def rc(a,b,n=1):
    global c;assert c.count(a)==n,('core',c.count(a),a[:90]);c=c.replace(a,b)
def rd(a,b,n=1):
    global d;assert d.count(a)==n,('draw',d.count(a),a[:90]);d=d.replace(a,b)
def rh(a,b,n=1):
    global h;assert h.count(a)==n,('page',h.count(a),a[:90]);h=h.replace(a,b)
rc("/* Evacuate: the island. A small city, two bridges, two tunnels, two shores, and the open sea to the north.","/* Evacuate: Manhattan below 59th Street, cut off by open sea to the north. Two tunnels west, two bridges east.")
rc("flood:195","flood:225");rc("shove:.9,","shove:.97,")
# lines: some end in Midtown, where trains turn round with everyone still aboard
rc("const l={n:r.n,hex:r.c,","const l={n:r.n,g:r.g,out0:P[0][0]<0||P[0][0]>100,out1:P[P.length-1][0]<0||P[P.length-1][0]>100,hex:r.c,")
rc("if(u0<L&&t.u>=L||t.u>=2*L){t.u=t.u>=2*L?0:L;t.last=null;t.v=0;t.dwell=K.layover;for(const x of l.X)if(x.lock.by===t)x.lock.by=null;","if(u0<L&&t.u>=L||t.u>=2*L){t.u=t.u>=2*L?0:L;t.last=null;t.v=0;const out=t.u?l.out1:l.out0;t.dwell=out?K.layover:1.5;for(const x of l.X)if(x.lock.by===t)x.lock.by=null;if(!out)return;")
rc("for(let k=0;k<K.trains;k++){const t={l,u:(k+.25)/K.trains*2*l.len","for(let n=l.n==='PATH'?1:2,k=0;k<n;k++){const t={l,u:(k+.25)/n*2*l.len")
rc("say(`The water took a ${l.n.toLowerCase()} train.`,4)","say(`The water took a ${lname(l)} train.`,4)")
rc("const q0={},q1={};","const q0={},q1={},lname=l=>l.g==='PATH'?'PATH':l.g.toLowerCase();")
rc("Z.tL=px(13*g);Z.tW=px(7.6*g)","Z.tL=px(10.5*g);Z.tW=px(6.2*g)");rc("Z.line=px(2.9*g);Z.gauge=px(8.6*g)","Z.line=px(2.2*g);Z.gauge=px(6*g)");rc("Z.st=px(5.2*g)","Z.st=px(4.5*g)")
rc("if(Math.abs(z)<.03)continue;const t=","if(a.hex===b.hex||Math.abs(z)<.05)continue;const t=")
rc("sn=clamp(Math.abs(z)/.36,.35,1);a.X.push","sn=clamp(Math.abs(z)/.36,.35,1);if(a.X.some(o=>o.o===b&&Math.abs(o.s-sa)<3))continue;a.X.push")
i=c.index("addCraft('boat',[21,90]");j=c.index("const rev=",i)
c=c[:i]+"addCraft('boat',[20,62],[2,74],.3);addCraft('boat',[34,104],[18,108],.6);addCraft('boat',[82,72],[96,76],.2);addCraft('boat',[92,104],[104,106],.5);\naddCraft('heli',[30,82],[6,84],.4);addCraft('heli',[62,86],[104,90],.7);\n"+c[j:]
rc("50+106*k+3.2*Math.sin(k*42)","38+118*k+3.2*Math.sin(k*42)")
rc("jamming the ${en[e].toLowerCase()}.","jamming the ${en[e]}.");rc("say(`The ${en[e].toLowerCase()} is moving.`,3)","say(`The ${en[e]} is moving.`,3)")
rd("on the ${v.B[0]<50?'west':'east'} shore.","in ${v.B[0]<50?'New Jersey':v.B[1]<68?'Queens':'Brooklyn'}.")
rd("name='the '+en[e].toLowerCase()","name='the '+en[e]");rd("title=e=>isX(e)?'The '+en[e].toLowerCase():'This street'","title=e=>isX(e)?'The '+en[e]:en[e]==='Broadway'?'Broadway':'This street'")
rd("`${l.n} line hooked. Its trains stop here now.`","`The ${lname(l)} line is hooked. Its trains stop here now.`");rd("`${l.n} line let go of that station.`","`The ${lname(l)} line let go of that station.`")
rd("The sea is coming from the north. Get them to either shore.","The sea is coming down from 59th Street. Get everyone to New Jersey, Queens or Brooklyn.")
rd("The sea is coming from the north. Rub off","The sea is coming down from 59th Street. Rub off")
rd("'The water is over the north shore.'","'The water is over 59th Street.'")
rd("cam.x=W/2;cam.y=H/2}","cam.x=W/2;cam.y=CY0}");rc("let cam={x:W/2,y:H/2,z:1}","const CY0=123;let cam={x:W/2,y:CY0,z:1}")
rd("const PLACE='the island'","const PLACE='Manhattan'")
rd("The island could not load","Manhattan could not load")
i=d.index("function legend(){");j=d.index("$('allLines').onclick",i)
d=d[:i]+"""const teams=[...new Set(lines.map(l=>l.g))].map(g=>({g,L:lines.filter(l=>l.g===g)})),BADGE={Red:'1 2 3',Blue:'A C',Green:'4 5 6',Yellow:'N Q R',Purple:'7',Gray:'L',PATH:'PATH'};
function legend(){let any=false;for(const t of teams){const S=t.L.flatMap(l=>l.S),n=S.filter(q=>q.on).length;any=any||n>0;t.btn.setAttribute('aria-pressed',n>0);t.btn.lastChild.textContent=n===S.length&&n?'All stops':n?n+(n>1?' stops':' stop'):'No stops'}const a=$('allLines');a.setAttribute('aria-pressed',any);a.textContent=any?'Stop none':'Stop all';dirty=true}
for(const t of teams){const b=document.createElement('button');b.innerHTML=`<b class="${t.g.length===4&&t.g==='PATH'?'wide':'dot'}" style="background:${t.L[0].hex}">${t.g==='PATH'?'PATH':BADGE[t.g].split(' ')[0]}</b><span></span>`;const nm=t.g==='PATH'?'PATH':t.g+' line';b.setAttribute('aria-label',nm+' '+BADGE[t.g]);b.onclick=()=>{const S=t.L.flatMap(l=>l.S);if(!S.length)return say('Pull that line onto a station first.',3);const on=!S.some(q=>q.on);for(const q of S)q.on=on;redo=true;legend();say(`${nm}: ${on?'all stops.':'no stops.'}`,2.5)};t.btn=b;$('legend').append(b)}
"""+d[j:]
rh('<title>Evacuate: the island</title>','<title>Evacuate Manhattan</title>');h=re.sub(r'<meta name="description"[^\n]*\n','<meta name="description" content="Evacuate Manhattan, a hand-inked map game. Two tunnels, two bridges, and the sea coming down from 59th Street.">\n<!-- Map: NYC Open Data street centerlines (via github.com/kjhealy/nycstreets), NYC borough boundaries, GSHHG shoreline. Simplified; subway routes are straightened. -->\n',h)
rh('A moving ink map of an island city','A moving ink map of lower Manhattan');rh('Drawing the island','Drawing Manhattan');rh('Leave the island now.','Leave Manhattan now.')
rh('<h2>Get them off the island</h2><p>The sea comes from the north. You decide who leaves, when, and which way.</p>','<h2>Get them off Manhattan</h2><p>This is Manhattan below 59th Street. The sea comes from the north. You decide who leaves, when, and which way.</p><p><b>Ways out.</b> The Lincoln and Holland tunnels go to New Jersey. The Williamsburg and Brooklyn bridges go to Brooklyn. Every train line runs off the island, but some trains turn around in Midtown first. The Lower East Side has no subway, so it needs you.</p>')
rh('</style>','#ui #legend button{min-width:0;min-height:29px;gap:5px;padding:2px 8px 3px 5px;font-size:13px}#ui #legend b{display:grid;place-items:center;width:18px;height:18px;border-radius:9px;color:#fff;font:bold 11px/1 Helvetica,Arial,sans-serif}#ui #legend b.wide{width:auto;padding:0 5px;border-radius:4px}#ui #legend button[aria-pressed="false"] b{opacity:.45}\n</style>')
import shutil;out='/home/claude/elasticlines/island/'
open(out+'index.html','w').write(h+'<script src="island-data.js"></script>\n<script>\n'+c+d+'\n</script>\n</body>\n</html>\n');shutil.copy('/home/claude/manh/out/island-data.js',out);print('manhattan built')
