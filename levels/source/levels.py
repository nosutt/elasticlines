"""One page, several maps. Takes the finished Manhattan game and makes everything that was about Manhattan come from LEVEL. Manhattan itself plays exactly as before."""
import re,json,os,shutil,sys
LIVE='live' in sys.argv;DISASTERS=not LIVE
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
R('<script src="island-data.js"></script>','<script>const LEVELS='+json.dumps(LV,ensure_ascii=False).replace('</','<\\/')+",LID=(q=>LEVELS[q]?q:'manhattan')(new URLSearchParams(location.search).get('level')),LEVEL=LEVELS[LID];document.title='Evacuate: '+LEVEL.name;document.write('<script src=\"'+LEVEL.data+'\"><\\/script>')</script>")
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
R("localStorage.setItem('evac-island-help','1')","localStorage.setItem(HELPKEY,'1')");R("localStorage.getItem('evac-island-help')","localStorage.getItem(HELPKEY)")
R("const PLACE=LEVEL.place","const HELPKEY='evac-island-help'+(LID==='manhattan'?'':'-'+LID),PLACE=LEVEL.place")
R("say('Try the controls while it is calm.',6);","for(const e of crossings)if(!isExit[eb[e]])fence('nocars',e);say('Try the controls while it is calm.',6);")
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
     'fire':dict(name='Fire',warn='The city is on fire',took='The fire took',sea='A fire is spreading, and the wind blows it north.',go='Get people out ahead of it.',help='<p><b>Fire.</b> It starts in the south and jumps from block to block. The wind pushes it north. A road closed to everyone is a firebreak, and slows it down. So does a park.</p>'),
     'virus':dict(name='Virus',warn='An outbreak has started',took='The virus stopped',sea='A virus is spreading.',go='Get the healthy out. Green means sick.',help='<p><b>Virus.</b> Green people are sick, and they infect anyone close to them. Most die within a minute or so. A sick person who reaches the shore does not count as saved. Shelter in place stops it from spreading inside. Circle the healthy ones, and keep the green ones out of your circle.</p><p>At 0:00 the city is sealed, and everyone still in it is lost.</p>'),
     'kraken':dict(name='Kraken',warn='Something is coming ashore',took='The kraken took',sea='Something huge is swimming toward the city.',go='It goes where the biggest crowd is.',help='<p><b>Kraken.</b> It climbs out of the sea and heads for the biggest crowd. It crushes blocks, blocks streets for a while, and sinks boats. People run a little faster than it does, so you can use one crowd to lead it away from another.</p><p>At 0:00 everyone still in the city is lost.</p>'),
     'meteors':dict(name='Meteors',warn='Meteors are falling',took='A meteor hit',sea='Meteors are falling.',go='A red circle shows where the next one lands.',help='<p><b>Meteors.</b> A red circle shows where each one will land. You have about six seconds to move people out of it. They fall faster as time goes on, and craters block streets for a while.</p><p>At 0:00 everyone still in the city is lost.</p>'),
     'nuke':dict(name='Nuke',warn='A bomb is in the city',time=210,sea='A bomb goes off in the middle of the city in three and a half minutes.',go='Get out, or get as far from it as you can.',help='<p><b>Nuke.</b> The bomb goes off at 0:00. Everyone in the red zone dies. In the orange zone more than half do, and in the yellow zone one in five. People inside are safer than people in the street, except in the red zone.</p>'),
     'ufos':dict(name='UFOs',warn='They are here',took='They took',sea='Three ships are coming, one after another.',go='They take people from the biggest crowds.',help='<p><b>UFOs.</b> Three ships arrive one after another. Each one flies to a big crowd, stops, and pulls people up in its beam. They cannot reach anyone indoors, or on a train, boat or helicopter.</p><p>At 0:00 everyone still in the city is lost.</p>')}
    PLAIN={'manhattan':'<p>This is Manhattan below 59th Street.</p><p><b>Ways out.</b> The Lincoln and Holland tunnels go to New Jersey. The Williamsburg and Brooklyn bridges go to Brooklyn. Every train line runs off the island.</p>','crescent':'<p>A curved island around a harbor. Boats can load inside the harbor and cut straight out to the east shore.</p><p><b>Ways out.</b> The West Tunnel, the North Bridge and the South Bridge. Four train lines leave the island.</p>','twins':'<p>Two islands. The north island has no road out. Its people must cross a bridge to the south island, or leave by train, boat or helicopter. Both bridges start closed to cars, so walkers can move.</p><p><b>Ways out.</b> The West Tunnel and the East Bridge, both on the south island. Four train lines leave the islands.</p>'}
    R("LEVEL=LEVELS[LID];document.title='Evacuate: '+LEVEL.name;","LEVEL=LEVELS[LID],DINFO="+json.dumps(INFO,ensure_ascii=False).replace('</','<\\/')+",PLAINS="+json.dumps(PLAIN).replace('</','<\\/')+",DID=(q=>DINFO[q]?q:'flood')(new URLSearchParams(location.search).get('d')),DI=DINFO[DID];document.title='Evacuate: '+LEVEL.name+(DID==='flood'?'':', '+DI.name);")
    R("time:300","time:DI.time||300");R("flood:LEVEL.flood","flood:DID==='flood'||DID==='waves'?LEVEL.flood:-1")
    R("const fY=t=>{","const fY=t=>{if(K.flood<0)return -9;");R("LEVEL.f[1]*k","LEVEL.f[1]*(DID==='waves'?.6:1)*k")
    R("function startEvac(){evac=true;evT=0;",open('/home/claude/levels/dis.js').read()+"function startEvac(){evac=true;beginDis();")
    R("function draw(){sizes();",open('/home/claude/levels/disdraw.js').read()+"function draw(){sizes();")
    # everything that asked about the water now asks whether the ground is deadly
    R("t.cars[1].y<front&&","deadly(t.cars[1].x,t.cars[1].y)&&");R("The water took a ${lname(l)} train.","${DI.took||'The water took'} a ${lname(l)} train.")
    R("evac&&q.st.y<front+4","evac&&bad(q.st.x,q.st.y,4)")
    R("if(evac&&front>0){lp(","if(evac&&(front>0||DID!=='flood')){lp(");R("if(q0.y<front+2&&q0.y<q1.y&&","if((q0.y<front+2&&q0.y<q1.y||doom[gcell(q0.x,q0.y)]<=evT+3&&doom[gcell(q1.x,q1.y)]>evT+3)&&")
    R("NY[v.pick.node]>front)S.push","!bad(NX[v.pick.node],NY[v.pick.node]))S.push");R("if(s.y>front+4&&s.L.some(q=>q.on))S.push","if(!bad(s.x,s.y,4)&&s.L.some(q=>q.on))S.push")
    R("s.node===n&&s.y>front+4&&","s.node===n&&!bad(s.x,s.y,4)&&");R("!(evac&&s.y<front+4)","!(evac&&bad(s.x,s.y,4))");R("evac&&!o.board&&o.y<front+4","evac&&!o.board&&bad(o.x,o.y,4)")
    R("evac&&p.y<front+8","evac&&bad(p.x,p.y,8)");R("evac&&p.y<front+5","evac&&bad(p.x,p.y,5)")
    R("if(f>front){front=f}","if(f>front){front=f}if(DNOW.tick)DNOW.tick(dt);")
    R("for(let e=0;e<ne;e++)if(!wet[e]){at(e,eL[e]*.5,tmp);if(tmp.y<front){wet[e]=1","for(let e=0;e<ne;e++)if(RUB&&wet[e]){at(e,eL[e]*.5,tmp);if(!bad(tmp.x,tmp.y)){wet[e]=0;ch=true}}else if(!wet[e]){at(e,eL[e]*.5,tmp);if(bad(tmp.x,tmp.y)){wet[e]=1");R("if(b.y1<front){b.gone=1;","if(b.y1<front||b.crush||doom[gcell(...b.c)]<=evT-1){b.gone=1;if(b.crush){for(let y=b.y0|0;y<=b.y1;y++)for(let x=Math.floor(b.x0);x<=b.x1;x++)if(pip(b.p,x+.5,y+.5)){const c=gcell(x+.5,y+.5);if(doom[c]>evT)doom[c]=evT}doomNew=true}")
    R("if(p.y<front&&p.st!=='out'","if(deadly(p.x,p.y)&&p.st!=='out'");R("if(c.y<front&&c.st!=='out'","if(deadly(c.x,c.y)&&c.st!=='out'")
    R("p.at=null;p.t=null;safe++;tally[how]=(tally[how]||0)+1;","p.at=null;p.t=null;if(p.sick){lost++;tally.sick=(tally.sick||0)+1}else{safe++;tally[how]=(tally[how]||0)+1}")
    R("if(b.k==='school')p.kid=1;","if(b.k==='school')p.kid=1;if(b.ill&&rnd()<.45)p.sick=evT;")
    R("function relay(){","function relay(){if(DNOW.fence)DNOW.fence();")
    R("if(!over&&(!left||!leftIn()))finish();","if(!over&&!(DNOW.end&&!left&&DNOW.end(dt))&&(!left||!leftIn()))finish();")
    # pictures
    R("if(evac&&front>-5)sea(1);","if(evac&&front>-5)sea(1);if(evac)drawDoom();")
    R("  gl.blendFunc(gl.DST_COLOR,gl.ZERO);const u=use(pVig)","  if(evac)drawDis();\n  gl.blendFunc(gl.DST_COLOR,gl.ZERO);const u=use(pVig)")
    R("r=Z.dot*p.r*(p.kid?.78:1);if(p.grp)","r=Z.dot*p.r*(p.kid?.78:1);if(p.sick&&evT-p.sick>4){disc(p.x,p.y,r*1.32,p.grp?p.grp.ink:INK.black);disc(p.x,p.y,r*.95,SICK)}else if(p.grp)")
    R("if(p.grp)disc(p.x,p.y,Z.tW*.2,p.grp.ink,1)}","if(p.sick)disc(p.x,p.y,Z.tW*.2,SICK,1);else if(p.grp)disc(p.x,p.y,Z.tW*.2,p.grp.ink,1)}")
    R("disc(x,y,r,p.grp?p.grp.ink:INK.light)","disc(x,y,r,p.sick?SICK:p.grp?p.grp.ink:INK.light)")
    # words
    R("LEVEL.sea+' Rub off the purple to let people go.':LEVEL.sea+' '+LEVEL.go","(DI.sea||LEVEL.sea)+' Rub off the purple to let people go.':(DI.sea||LEVEL.sea)+' '+(DI.go||LEVEL.go)")
    R("'The water took","'The water took",0) if 0 else None
    R("$('hWays').innerHTML=LEVEL.help;","$('hWays').innerHTML=DID==='flood'?LEVEL.help:DI.help+PLAINS[LID];if(DI.warn)$('warn').querySelector('b').textContent=DI.warn;")
    R("LID==='manhattan'&&\"https","LID==='manhattan'&&DID==='flood'&&\"https")
    R("(LID==='manhattan'?'':'?level='+LID)","(LID==='manhattan'&&DID==='flood'?'':'?level='+LID+'&d='+DID)")
    R("(LID==='manhattan'?'':'-'+LID),PLACE=LEVEL.place","(LID==='manhattan'?'':'-'+LID)+(DID==='flood'?'':'-'+DID),PLACE=LEVEL.place")
    R("I saved ${p}% of ${PLACE}\\n","I saved ${p}% of ${PLACE}${DID==='flood'?'':{waves:' from two waves',fire:' from the fire',virus:' from the virus',kraken:' from the kraken',meteors:' from the meteors',nuke:' from the bomb',ufos:' from the UFOs'}[DID]}\\n")
    R("not long before the water reaches them","not long before the danger reaches them")
    R("$('hTitle').textContent=","if(DID==='nuke')$('rSafe').previousElementSibling.textContent='Survived';$('hTitle').textContent=")
    # one button opens both choices
    i=s.index("for(const k in LEVELS){");j=s.index("\n",i)
    s=s[:i]+"""{const go=(l,d)=>{location.search='?level='+l+'&d='+d},b0=$('pick');b0.firstChild.textContent=LEVEL.name+' · '+DI.name;b0.onclick=()=>{const on=$('levels').hidden;$('levels').hidden=!on;b0.setAttribute('aria-expanded',on)};
for(const[id,S,cur]of[['maps',LEVELS,LID],['dangers',DINFO,DID]])for(const k in S){const b=document.createElement('button');b.textContent=S[k].name;b.setAttribute('aria-pressed',k===cur);b.onclick=()=>{if(k!==cur)id==='maps'?go(k,DID):go(LID,k)};$(id).append(b)}cv.addEventListener('pointerdown',()=>{$('levels').hidden=true;b0.setAttribute('aria-expanded',false)},true)}"""+s[j:]
    R('<div id="levels" role="group" aria-label="Level"></div>','<div id="levels" hidden><div id="maps" role="group" aria-label="City"></div><div id="dangers" role="group" aria-label="Disaster"></div></div><button id="pick" aria-expanded="false" aria-controls="levels">Level<svg class="chev" width="11" height="8" viewBox="0 0 11 8" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M1.5 6l4-4 4 4"/></svg></button>')
    R("$('levels').hidden=true;$('levels').style.display='none';","$('levels').hidden=true;$('pick').hidden=true;$('pick').style.display='none';")
    R("#ui #levels{display:flex;gap:6px}","#ui #levels:not([hidden]){display:grid;gap:9px}#ui #maps,#ui #dangers{display:grid;gap:6px;grid-template-columns:repeat(3,minmax(0,1fr))}#ui #dangers{grid-template-columns:repeat(4,minmax(0,1fr))}#ui #pick{display:flex;align-items:center;justify-content:center;gap:9px;min-height:44px;font-size:16px}")
    R("window.G={K,","window.G={doom,get DD(){return DD},DID,DNOW,get evT(){return evT},K,")
if LIVE:
    out='/home/claude/elasticlines/island/'
else:
    out='/home/claude/levels/site/levels/';os.makedirs('/home/claude/levels/site/island',exist_ok=True);shutil.copy('/home/claude/elasticlines/island/island-data.js','/home/claude/levels/site/island/')
os.makedirs(out,exist_ok=True);open(out+'index.html','w').write(s)
for k in('crescent','twins'):shutil.copy(f'/home/claude/levels/out/{k}.js',out)
print('levels built',out)
