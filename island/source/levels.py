"""One page, several maps. Takes the finished Manhattan game and makes everything that was about Manhattan come from LEVEL. Manhattan itself plays exactly as before."""
import re,json,os,shutil,sys
LIVE='live' in sys.argv;DISASTERS=True
s=open('/home/claude/levels/base.html').read()
def R(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
help_=re.search(r'<h2>Get them off Manhattan</h2>(<p>This is Manhattan.*?</p><p><b>Ways out\.</b>.*?</p>)',s).group(1)
LV={
 'manhattan':dict(name='Manhattan',place='Manhattan',data='../island/island-data.js',sea='The sea is coming down from 59th Street.',over='The water is over 59th Street.',go='Get everyone to New Jersey, Queens or Brooklyn.',drop=['in New Jersey','in Queens','in Brooklyn',68],flood=225,f=[38,118],help=help_,craft=None),
 'crescent':dict(name='Crescent',place='the Crescent',data='crescent.js',sea='The sea is coming from the north.',over='The water is over the north tip.',go='The harbor is their shortcut. Get everyone to either shore.',drop=['on the west shore','on the east shore','on the east shore',0],flood=225,f=[38,118],
   help='<p>A curved island around a harbor. The sea comes from the north and reaches the top tip first.</p><p><b>The shortcut.</b> On foot, it is a long way round the curve. Boats can load inside the harbor and cut straight out to the east shore.</p><p><b>Ways out.</b> The West Tunnel, the North Bridge, which floods early, and the South Bridge. Four train lines leave the island.</p>',
   craft=[['boat',[60,76],[100,80],.3],['boat',[56,100],[101,100],.6],['boat',[62,124],[101,120],.2],['boat',[22,120],[8,124],.5],['heli',[72,56],[108,52],.4],['heli',[36,92],[-2,86],.7]]),
 'twins':dict(name='Twins',place='the Twins',data='twins.js',sea='The sea is coming from the north.',over='The water is over the north island.',go='The north island has no road out. Get them across, or out by boat and train.',drop=['on the west shore','on the east shore','on the east shore',0],flood=225,f=[38,118],
   help='<p>Two islands. The sea comes from the north, so the north island goes under first.</p><p><b>The squeeze.</b> The north island has no road out. Its people must cross the Mill Bridge or the Market Bridge to the south island, or leave by train, boat or helicopter. Both bridges start closed to cars, so walkers can move.</p><p><b>Ways out.</b> The West Tunnel and the East Bridge, both on the south island. Four train lines leave the islands.</p>',
   craft=[['boat',[17,70],[7,74],.3],['boat',[78,74],[95,78],.6],['boat',[24,122],[7,124],.2],['boat',[82,120],[96,118],.5],['heli',[48,60],[104,60],.4],['heli',[40,84],[0,88],.7]])}
if LIVE:LV['manhattan']['data']='island-data.js'
R('<script src="island-data.js"></script>','<script>const LEVELS='+json.dumps(LV,ensure_ascii=False).replace('</','<\\/')+",LID=(q=>LEVELS[q]?q:'manhattan')(new URLSearchParams(location.search).get('level')),LEVEL=LEVELS[LID];document.title='Evacuate: '+LEVEL.name;document.write('<script src=\"'+LEVEL.data+'?v=BUILDID'+'\"><\\/script>')</script>")
R('<title>Evacuate Manhattan</title>','<title>Evacuate</title>')
R('A moving ink map of lower Manhattan','A moving ink map of an island city');R('Leave Manhattan now.','Leave the island now.');R('Drawing Manhattan','Drawing the map')
R('<h2>Get them off Manhattan</h2>'+help_,'<h2 id="hTitle"></h2><div id="hWays"></div>')
R("'Manhattan could not load on this browser.'","'This map could not load on this browser.'")
# two islands can both be home, and a bridge between them is not a way out
R("ground[j*GW+i]=k+1","ground[j*GW+i]=g.home?1:k+1")
R("for(const i of crossings)isExit[eb[i]]=1;","for(const i of crossings)if(adj[eb[i]].length===1)isExit[eb[i]]=1;")
R("(isX(i)?K.cross:1)));","(isX(i)?(isExit[eb[i]]?K.cross:.85):1)));")
R("flood:225","flood:LEVEL.flood");R("38+118*k","LEVEL.f[0]+LEVEL.f[1]*k")
i=s.index("addCraft('boat',[20,62]");j=s.index("const rev=",i);s=s[:i]+"if(LEVEL.craft)for(const c of LEVEL.craft)addCraft(...c);else{"+s[i:j].rstrip()+"}\n"+s[j:]
R("in ${v.B[0]<50?'New Jersey':v.B[1]<68?'Queens':'Brooklyn'}.","${LEVEL.drop[v.B[0]<50?0:v.B[1]<LEVEL.drop[3]?1:2]}.")
R("const PLACE='Manhattan'","const PLACE=LEVEL.place")
R("SCORES={\"url\": \"https://eyuxfkytevxqrtgpogjv.supabase.co\"","SCORES={\"url\":LID==='manhattan'&&\"https://eyuxfkytevxqrtgpogjv.supabase.co\"")
R("'The water is over 59th Street.'","LEVEL.over")
R("'The sea is coming down from 59th Street. Rub off the purple to let people go.':'The sea is coming down from 59th Street. Get everyone to New Jersey, Queens or Brooklyn.'","LEVEL.sea+' Rub off the purple to let people go.':LEVEL.sea+' '+LEVEL.go")
R("const url=location.origin+location.pathname","const url=location.origin+location.pathname+(LID==='manhattan'?'':'?level='+LID)")
R("${t.g==='PATH'?'PATH':BADGE[t.g].split(' ')[0]}","${LID!=='manhattan'?'':t.g==='PATH'?'PATH':BADGE[t.g].split(' ')[0]}")
R("nm+' '+BADGE[t.g]","LID==='manhattan'?nm+' '+BADGE[t.g]:nm")
R("/* calm */","for(const e of crossings)if(!isExit[eb[e]])fence('nocars',e);")
# choosing a level, only while the city is calm
i=s.index('<div id="mode"');s=s[:i]+'<div id="levels" role="group" aria-label="Level"></div>\n'+s[i:]
R('/* folded tools */','#ui #levels{display:flex;gap:6px}#ui #levels button{flex:1 1 0;min-width:0;min-height:40px;padding:5px 6px;font-size:14px}#ui #levels button[aria-pressed="true"]{background:#17110F;color:#F6EEDD}\n/* folded tools */')
R("function setMode(on,quiet)","$('hTitle').textContent='Get them off '+LEVEL.place;$('hWays').innerHTML=LEVEL.help;\nfor(const k in LEVELS){const b=document.createElement('button');b.textContent=LEVELS[k].name;b.setAttribute('aria-pressed',k===LID);b.onclick=()=>{if(k!==LID)location.search=k==='manhattan'?'':'?level='+k};$('levels').append(b)}\nfunction setMode(on,quiet)")
R("$('mode').hidden=true;","$('mode').hidden=true;$('levels').hidden=true;$('levels').style.display='none';")
print('left over:',sorted(set(re.findall(r"[^\n'\"`]{0,30}(?:59th|New Jersey|Brooklyn)[^\n'\"`]{0,30}",s.split('LID=(q')[1]))))

# ---------- disasters ----------
if DISASTERS:
    INFO={
     'flood':dict(name='Flood'),
     'waves':dict(name='Two waves',sea='The sea is coming from the north, and then from the south.',go='Get everyone out through the middle.',help='<p><b>Two waves.</b> The first comes from the north. After two minutes a second comes from the south. The middle stays dry the longest.</p>'),
     'fire':dict(name='Fire',warn='The city is on fire',took='The fire took',sea='A fire has started.',go='Get people out ahead of it.',help='<p><b>Fire.</b> It can start on any block, and it jumps from block to block. It runs faster with the wind. Both are different every game. A road closed to everyone is a firebreak, and slows it down. So does a park.</p>'),
     'virus':dict(name='Virus',warn='An outbreak has started',took='The virus stopped',sea='A virus is spreading.',go='Keep people healthy until the cure arrives. Green means infected.',help='<p><b>Virus.</b> A cure arrives at 0:00. Everyone still healthy then is saved, in the city or out of it. If every building is empty and nobody is infected, you win early.</p><p><b>Green people are infected.</b> About ten seconds after they turn green, they start to infect anyone close to them. They die in about 40 seconds, even on a boat or a train. An infected person who gets out does not count as saved. A circle picks up everyone inside it, sick or healthy, so who you circle together is up to you.</p><p><b>Green buildings are infected.</b> The virus moves from building to building and turns each one green. It runs through everyone inside, and they come out sick, so hiding indoors does not work. Get people out before the green reaches them.</p><p><b>Hospitals and churches.</b> They fill with green as their clocks run down. At zero the doors open, and everyone who spills out is infected. Clear the streets around them first. Or tap one to open it early. The less green it has, the fewer are infected.</p>'),
     'kraken':dict(name='Kraken',warn='Something is coming ashore',took='The kraken took',sea='Something huge is swimming toward the city.',go='It goes where the biggest crowd is.',help='<p><b>Kraken.</b> It climbs out of the sea and heads for the biggest crowd. It crushes blocks, blocks streets for a while, and sinks boats. People run a little faster than it does, so you can use one crowd to lead it away from another.</p><p>At 0:00 everyone still in the city is lost.</p>'),
     'meteors':dict(name='Meteors',warn='Meteors are falling',took='A meteor hit',sea='Meteors are falling.',go='A red circle shows where the next one lands.',help='<p><b>Meteors.</b> A red circle shows where each one will land. You have about six seconds to move people out of it. They fall faster as time goes on, and craters block streets for a while.</p><p>At 0:00 everyone still in the city is lost.</p>'),
     'nuke':dict(name='Nuke',warn='A bomb is hidden in the city',took='The radiation took',sea='A bomb is hidden somewhere in the city.',go='Nobody knows where it is, or when it goes off.',help='<p><b>Nuke.</b> A bomb is hidden somewhere in the city, in a different place every game. It goes off without warning, some time in the first two minutes. Then the radiation spreads outward from it, until it covers nearly everything. Watch where it starts, and get people away from it.</p>'),
     'ufos':dict(name='UFOs',warn='They are here',took='The UFOs hit',sea='UFOs are attacking the city.',go='They fly straight across and fire at anything.',help='<p><b>UFOs.</b> They cross the city in straight passes, from any side, and fire at random. Their shots smash blocks, sink boats and block streets for a while. They come more often as time goes on.</p><p>At 0:00 everyone still in the city is lost.</p>')}
    PLAIN={'manhattan':'<p>This is Manhattan below 59th Street.</p><p><b>Ways out.</b> The Lincoln and Holland tunnels go to New Jersey. The Williamsburg and Brooklyn bridges go to Brooklyn. Every train line runs off the island.</p>','crescent':'<p>A curved island around a harbor. Boats can load inside the harbor and cut straight out to the east shore.</p><p><b>Ways out.</b> The West Tunnel, the North Bridge and the South Bridge. Four train lines leave the island.</p>','twins':'<p>Two islands. The north island has no road out. Its people must cross a bridge to the south island, or leave by train, boat or helicopter. Both bridges start closed to cars, so walkers can move.</p><p><b>Ways out.</b> The West Tunnel and the East Bridge, both on the south island. Four train lines leave the islands.</p>'}
    R("LEVEL=LEVELS[LID];document.title='Evacuate: '+LEVEL.name;","LEVEL=LEVELS[LID],DINFO="+json.dumps(INFO,ensure_ascii=False).replace('</','<\\/')+",PLAINS="+json.dumps(PLAIN).replace('</','<\\/')+",DID=(q=>DINFO[q]?q:'flood')(new URLSearchParams(location.search).get('d')),DI=DINFO[DID];document.title='Evacuate: '+LEVEL.name+(DID==='flood'?'':', '+DI.name);")
    R("time:300","time:DI.time||300");R("flood:LEVEL.flood","flood:DID==='flood'||DID==='waves'?LEVEL.flood:-1")
    R("const fY=t=>{","const fY=t=>{if(K.flood<0)return -9;");R("LEVEL.f[1]*k","LEVEL.f[1]*(DID==='waves'?.6:1)*k")
    R("function startEvac(){evac=true;evT=0;",open('/home/claude/levels/dis.js').read()+"function startEvac(){evac=true;beginDis();")
    R("function draw(){sizes();",open('/home/claude/levels/disdraw.js').read()+"function draw(){sizes();")
    # everything that asked about the water now asks whether the ground is deadly
    R("t.cars[1].y<front&&","deadly(t.cars[1].x,t.cars[1].y)&&");R("The water took a ${lname(l)} train.","${DI.took||'The water took'} a ${lname(l)} train.")
    R("evac&&q.st.y<front+4","evac&&(bad(q.st.x,q.st.y,4)||q.cut)")
    R("if(evac&&front>0){lp(","if(evac&&!RUB&&(front>0||DID!=='flood')){lp(");R("if(q0.y<front+2&&q0.y<q1.y&&","if((q0.y<front+2&&q0.y<q1.y||doom[gcell(q0.x,q0.y)]<=evT+3&&doom[gcell(q1.x,q1.y)]>evT+3)&&")
    R("NY[v.pick.node]>front)S.push","!bad(NX[v.pick.node],NY[v.pick.node]))S.push");R("if(s.y>front+4&&s.L.some(q=>q.on))S.push","if(!shutSt(s)&&s.L.some(q=>q.on))S.push")
    R("s.node===n&&s.y>front+4&&","s.node===n&&!shutSt(s)&&");R("!(evac&&s.y<front+4)","!(evac&&shutSt(s))");R("evac&&!o.board&&o.y<front+4","evac&&!o.board&&shutSt(o)")
    R("evac&&p.y<front+8","evac&&bad(p.x,p.y,8)");R("evac&&p.y<front+5","evac&&bad(p.x,p.y,5)")
    R("if(f>front){front=f}","if(f>front){front=f}if(DNOW.tick)DNOW.tick(dt);cuts(dt);")
    R("for(let e=0;e<ne;e++)if(!wet[e]){at(e,eL[e]*.5,tmp);if(tmp.y<front){wet[e]=1","for(let e=0;e<ne;e++)if(RUB&&wet[e]){at(e,eL[e]*.5,tmp);if(!bad(tmp.x,tmp.y)){wet[e]=0;ch=true}}else if(!wet[e]){at(e,eL[e]*.5,tmp);if(bad(tmp.x,tmp.y)){wet[e]=1");R("if(b.y1<front){b.gone=1;","if(b.y1<front||b.crush||doom[gcell(...b.c)]<=evT-1){b.gone=1;if(b.crush){for(let y=b.y0|0;y<=b.y1;y++)for(let x=Math.floor(b.x0);x<=b.x1;x++)if(pip(b.p,x+.5,y+.5)){const c=gcell(x+.5,y+.5);if(doom[c]>evT)doom[c]=evT}doomNew=true}")
    R("if(p.y<front&&p.st!=='out'","if(deadly(p.x,p.y)&&p.st!=='out'");R("if(c.y<front&&c.st!=='out'","if(deadly(c.x,c.y)&&c.st!=='out'")
    R("p.at=null;p.t=null;safe++;tally[how]=(tally[how]||0)+1;","p.at=null;p.t=null;if(p.sick){lost++;tally.sick=(tally.sick||0)+1}else{safe++;tally[how]=(tally[how]||0)+1}")
    R("late[b.k]=1;say({","late[b.k]=1;if(evT>10)say({")
    R("{t.u=2*L-t.u;","{turnBack(t,p,len);if(t.dwell>0)return;")
    R("function moveTrain(t,dt){","function moveTrain(t,dt){if(t.swT>0)t.swT-=dt;")
    s,n_=re.subn(r"function placeTrain\(t\)\{const l=t\.l,p=tpos\(t\),off=(track\([^;]*\));",r"function placeTrain(t){const l=t.l,p=tpos(t),off=\1*(t.swT>0?1-2*Math.max(0,t.swT)/1.1:1);",s);assert n_==1
    R("if(b.k==='school')p.kid=1;","if(b.k==='school')p.kid=1;if(b.ail&&b.ail.length&&rnd()<b.ail.length/(b.n+1)){const q=b.ail.pop();p.sick=q[0];p.k0=q[1]}")
    R("const b=p.hb;b.n++;","const b=p.hb;b.n++;if(p.sick)(b.ail=b.ail||[]).push([p.sick,p.k0]);")
    R("function relay(){","function relay(){if(DNOW.fence)DNOW.fence();")
    R("if(!over&&(!left||!leftIn()))finish();","if(!over&&(!left||!leftIn()))finish();")
    # virus: infected buildings turn green, hospitals and churches spill out sick, and the clock is a cure on its way
    R("c*=1.+.085*cl+.05*h;O=vec4(c,1.);}","if(B.y<.5&&B.w<9e3){vec3 g=mix(vec3(.40,.66,.16),vec3(.55,.79,.27),B.x);g=mix(mix(c,g,.68),g,ink(w.y-B.z+rag(w,1.6)));c=mix(c,g,ink(w.y-B.w+rag(w,2.4))*hot);}c*=1.+.085*cl+.05*h;O=vec4(c,1.);}")
    if 'texelFetch(S,ivec2(i,0),0)' in s:
        R("i==65534?1.:0.,1e4,0.)","i==65534?1.:0.,1e4,1e4)");R("B=vec4(s,0.,q.x,0.);","B=vec4(s,0.,q.x,texelFetch(S,ivec2(i,1),0).x);")
        R("bd=new Float32Array(blocks.length*4)","bd=new Float32Array(blocks.length*8).fill(1e4)");R("gl.RGBA32F,blocks.length,1,0","gl.RGBA32F,blocks.length,2,0");R("0,0,0,blocks.length,1,gl.RGBA","0,0,0,blocks.length,2,gl.RGBA")
        R("if(b.dl===b.line&&b.dt===b.tr)return;","const gz=green(b);if(b.dl===b.line&&b.dt===b.tr&&b.dg===gz)return;b.dg=gz;bd[(blocks.length+i)*4]=gz;")
    else:
        R("if(b.dl===b.line)continue;b.dl=b.line;for(let k=0;k<n;k++)bd[(o+k)*4+2]=b.line-.3}","const gz=green(b);if(b.dl===b.line&&b.dg===gz)continue;b.dl=b.line;b.dg=gz;for(let k=0;k<n;k++){bd[(o+k)*4+2]=b.line-.3;bd[(o+k)*4+3]=gz}}")
    R("if(b.held){if(b.nv&&left<b.hit+b.nv)","if(b.held&&PLG(b)&&left<=b.leave)release(b,b.c[0],b.c[1]);if(b.held){if(b.nv&&left<b.hit+b.nv)")
    R("b.open=1;if(!late[b.k])","b.open=1;b.f0=1;if(PLG(b)&&!b.hot)taint(b);if(!late[b.k])")
    R("if(evT>10)say({church:","if(PLG(b))say(b.k==='church'?'The churches are opening. Everyone inside is infected.':'The hospitals are opening. Everyone inside is infected.',7);else if(evT>10)say({church:")
    R("if(b.k==='hospital')p.slow=1;","if(b.k==='hospital')p.slow=1;if(PLG(b)&&rnd()<rotF(b))p.sick=evT;")
    R("s=stationAt(x,y);if(s){press={...o,s};return}","b=doorAt(x,y),s=b?null:stationAt(x,y);if(s||b){press={...o,s,b};return}")
    R("const s=press.s;press=null;if(n==='pointerup')toggle(s);return","const s=press.s,b=press.b;press=null;if(n==='pointerup')b?openEarly(b):toggle(s);return")
    R("function finish(){over=true;","function finish(){over=true;if(DID==='virus')safe+=Math.max(0,leftIn()-sickIn());")
    R("`You saved ${p}% of the city`","`You saved ${p}% of the city${DID==='virus'?' from the virus':''}`")
    s=re.sub(r"<dl><dt>([^<]*)</dt>",r'<dl><dt id="rOk">\1</dt>',s,count=1);R("<dt>Died</dt>",'<dt id="rNo">Died</dt>')
    R("${f(safe)} made it out, ${f(goal0-safe)} died.","${f(safe)} ${DID==='virus'?'stayed healthy':'made it out'}, ${f(goal0-safe)} ${DID==='virus'?'did not':'died'}.")
    R("if(!over&&(!left||!leftIn()))finish();","if(DID==='virus'&&!over){if(!DD.near&&left<60){DD.near=1;say('The cure is one minute away. Keep the healthy ones healthy.',6)}if(evT>15&&!sickIn()&&!homes.some(b=>b.n>0&&!b.gone))finish()}if(!over&&(!left||!leftIn()))finish();")
    R("$('time').innerHTML=(t/60|0)+':'+String(t%60).padStart(2,'0')+","const tt=(t/60|0)+':'+String(t%60).padStart(2,'0');$('time').innerHTML=(DID==='virus'?`<span id=\"cure\"><i>Cure in</i>${tt}</span>`:tt)+")
    R("window.G={K,","if(DID==='virus'){$('rOk').textContent='Stayed healthy';$('rNo').textContent='Died or infected'}\nwindow.G={K,sickIn,finish,PLG,green,openEarly,")
    R("</style>","#cure{display:inline-grid;vertical-align:middle;font-size:18px;line-height:15px;text-align:center}#cure i{font:normal 11px/12px Georgia,serif}</style>")
    # pictures
    R("if(evac&&front>-5)sea(1);","if(evac&&front>-5)sea(1);if(evac)drawDoom();")
    R("  gl.blendFunc(gl.DST_COLOR,gl.ZERO);const u=use(pVig)","  if(evac)drawDis();\n  gl.blendFunc(gl.DST_COLOR,gl.ZERO);const u=use(pVig)")
    R("r=Z.dot*p.r*(p.kid?.78:1);if(p.grp)","r=Z.dot*p.r*(p.kid?.78:1);if(p.sick){disc(p.x,p.y,r*1.32,p.grp?p.grp.ink:INK.black);disc(p.x,p.y,r*.95,SICK)}else if(p.grp)")
    R("if(p.grp)disc(p.x,p.y,Z.tW*.2,p.grp.ink,1)}","if(p.sick)disc(p.x,p.y,Z.tW*.2,SICK,1);else if(p.grp)disc(p.x,p.y,Z.tW*.2,p.grp.ink,1)}")
    R("disc(x,y,r,p.grp?p.grp.ink:INK.light)","disc(x,y,r,p.sick?SICK:p.grp?p.grp.ink:INK.light)")
    # words
    R("LEVEL.sea+' Rub off the purple to let people go.':LEVEL.sea+' '+LEVEL.go","(DI.sea||LEVEL.sea)+' Rub off the purple to let people go.':(DI.sea||LEVEL.sea)+' '+(DNOW.wind?'The wind is blowing it '+DNOW.wind()+'. ':'')+(DI.go||LEVEL.go)")
    R("'The water took","'The water took",0) if 0 else None
    R("$('hWays').innerHTML=LEVEL.help;","$('hWays').innerHTML=DID==='flood'?LEVEL.help:DI.help+PLAINS[LID];if(DI.warn)$('warn').querySelector('b').textContent=DI.warn;")
    # every city and every disaster has its own top 10, and a name can be up to 12 letters or numbers
    R("LID==='manhattan'&&\"https","\"https")
    R("MAPID=PLACE==='New York'?'nyc':'island'","MAPID=(LID==='manhattan'?'island':LID)+(DID==='flood'?'':'-'+DID)")
    R('maxlength="3" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Your initials" placeholder="AAA"','maxlength="12" autocomplete="off" autocapitalize="characters" autocorrect="off" spellcheck="false" enterkeyhint="done" aria-label="Your name" placeholder="NAME"')
    R("You made today\\'s top 10. Enter your initials.","You made today\\'s top 10. Enter your name.")
    R("const v=$('ini').value.toUpperCase().replace(/[^A-Z]/g,'')","const v=$('ini').value.toUpperCase().replace(/[^A-Z0-9 ]/g,'').replace(/ +/g,' ').trim()")
    R("if(v.length!==3){$('say10').textContent='Three letters, please.';return}","if(!v){$('say10').textContent='Type a name first.';return}")
    R("/letters/.test(x.message)","/letters|name/.test(x.message)")
    R("$('ini').value.toUpperCase().replace(/[^A-Z]/g,'').slice(0,3)","$('ini').value.toUpperCase().replace(/[^A-Z0-9 ]/g,'').slice(0,12)")
    R("#ini{box-sizing:border-box;width:112px;","#ini{box-sizing:border-box;flex:1 1 0;min-width:0;");R('font:bold 25px/1 "Courier New",monospace;letter-spacing:7px;text-align:center;text-transform:uppercase;padding:0 0 0 7px}#ui #result #enter button{flex:1;width:auto;','font:bold 20px/1 "Courier New",monospace;letter-spacing:1px;text-align:center;text-transform:uppercase;padding:0 6px}#ui #result #enter button{flex:0 0 84px;width:auto;')
    R("grid-template-columns:27px 52px 50px 1fr;","grid-template-columns:27px minmax(0,1fr) 46px 78px;");R("#top10 li span:nth-child(2){font-weight:bold;letter-spacing:1px}","#top10 li span:nth-child(2){font-weight:bold;font-size:15px;white-space:nowrap}")
    R("(LID==='manhattan'?'':'?level='+LID)","(LID==='manhattan'&&DID==='flood'?'':'?level='+LID+'&d='+DID)")
    R("I saved ${p}% of ${PLACE}\\n","I saved ${p}% of ${PLACE}${DID==='flood'?'':{waves:' from two waves',fire:' from the fire',virus:' from the virus',kraken:' from the kraken',meteors:' from the meteors',nuke:' from the bomb',ufos:' from the UFOs'}[DID]}\\n")
    R("not long before the water reaches them","not long before the danger reaches them")
    # one button opens both choices
    i=s.index("for(const k in LEVELS){");j=s.index("\n",i)
    s=s[:i]+"""{const go=(l,d)=>{location.search='?level='+l+'&d='+d},b0=$('pick');b0.firstChild.textContent=LEVEL.name+' · '+DI.name;b0.onclick=()=>{const on=$('levels').hidden;$('levels').hidden=!on;b0.setAttribute('aria-expanded',on)};
for(const[id,S,cur]of[['maps',LEVELS,LID],['dangers',DINFO,DID]])for(const k in S){const b=document.createElement('button');b.textContent=S[k].name;b.setAttribute('aria-pressed',k===cur);b.onclick=()=>{if(k!==cur)id==='maps'?go(k,DID):go(LID,k)};$(id).append(b)}cv.addEventListener('pointerdown',()=>{$('levels').hidden=true;b0.setAttribute('aria-expanded',false)},true)}"""+s[j:]
    R('<div id="levels" role="group" aria-label="Level"></div>','<div id="levels" hidden><div id="maps" role="group" aria-label="City"></div><div id="dangers" role="group" aria-label="Disaster"></div></div><button id="pick" aria-expanded="false" aria-controls="levels">Level<svg class="chev" width="11" height="8" viewBox="0 0 11 8" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M1.5 6l4-4 4 4"/></svg></button>')
    R("$('levels').hidden=true;$('levels').style.display='none';","$('levels').hidden=true;$('pick').hidden=true;$('pick').style.display='none';")
    R("#ui #levels{display:flex;gap:6px}","#ui #levels:not([hidden]){display:grid;gap:9px}#ui #maps,#ui #dangers{display:grid;gap:6px;grid-template-columns:repeat(3,minmax(0,1fr))}#ui #dangers{grid-template-columns:repeat(4,minmax(0,1fr))}#ui #pick{display:flex;align-items:center;justify-content:center;gap:9px;min-height:44px;font-size:16px}")
    R("window.G={K,","window.G={doom,bad,gcell,get DD(){return DD},DID,DNOW,get evT(){return evT},K,")
    # surprise me: the page picks a disaster and keeps it to itself until you see it
    R("DID=(q=>DINFO[q]?q:'flood')(new URLSearchParams(location.search).get('d')),","SUR=new URLSearchParams(location.search).get('d')==='surprise',DID=(q=>{if(!SUR)return DINFO[q]?q:'flood';let w='';try{w=sessionStorage.getItem('lastSurprise')}catch(e){}const A=Object.keys(DINFO).filter(k=>k!==w),k=A[Math.random()*A.length|0];try{sessionStorage.setItem('lastSurprise',k)}catch(e){}return k})(new URLSearchParams(location.search).get('d')),")
    R("(DID==='flood'?'':', '+DI.name)","(SUR?', Surprise me':DID==='flood'?'':', '+DI.name)")
    R("' · '+DI.name;","' · '+(SUR?'Surprise me':DI.name);")
    R("[['maps',LEVELS,LID],['dangers',DINFO,DID]]","[['maps',LEVELS,LID],['dangers',{...DINFO,surprise:{name:'Surprise me'}},SUR?'surprise':DID]]")
    R("b.onclick=()=>{if(k!==cur)id==='maps'?go(k,DID):go(LID,k)};","if(k==='surprise')b.id='sur';b.onclick=()=>{if(k!==cur)id==='maps'?go(k,SUR?'surprise':DID):go(LID,k)};")
    R("if(DI.warn)$('warn').querySelector('b').textContent=DI.warn;","if(DI.warn)$('warn').querySelector('b').textContent=DI.warn;const realHelp=$('hWays').innerHTML;if(SUR){$('warn').querySelector('b').textContent='Something is coming';$('hWays').innerHTML='<p><b>Surprise me.</b> The game picks the disaster and does not tell you which one. You find out when you see it. Once the evacuation starts, this page explains it.</p>'+PLAINS[LID]}")
    R("newRun();left=K.time;startEvac();","newRun();left=K.time;startEvac();if(SUR)$('hWays').innerHTML=realHelp;")
    R("say(shelter?(DI.sea||LEVEL.sea)+' Rub off","say(SUR?'Something is coming. Get everyone out.'+(shelter?' Rub off the purple to let people go.':''):shelter?(DI.sea||LEVEL.sea)+' Rub off")
    R("if(SCORES.url)ask('top',{p_map:MAPID}).then(t=>{if(evac)return;","if(SCORES.url&&!SUR)ask('top',{p_map:MAPID}).then(t=>{if(evac)return;")
    R("% of the city${DID==='virus'?' from the virus':''}`","% of the city${DID==='virus'?' from the virus':SUR?{flood:' from the flood',waves:' from two waves',fire:' from the fire',kraken:' from the kraken',meteors:' from the meteors',nuke:' from the bomb',ufos:' from the UFOs'}[DID]:''}`")
    R("</style>","#ui #sur{grid-column:1/-1}</style>")
if LIVE:
    out='/home/claude/elasticlines/island/'
else:
    out='/home/claude/levels/site/levels/';os.makedirs('/home/claude/levels/site/island',exist_ok=True);shutil.copy('/home/claude/elasticlines/island/island-data.js','/home/claude/levels/site/island/')
os.makedirs(out,exist_ok=True);open(out+'index.html','w').write(s)
for k in('crescent','twins'):shutil.copy(f'/home/claude/levels/out/{k}.js',out)
print('levels built',out)
