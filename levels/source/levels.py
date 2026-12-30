"""One page, several maps. Takes the finished Manhattan game and makes everything that was about Manhattan come from LEVEL. Manhattan itself plays exactly as before."""
import re,json,os,shutil,sys
LIVE='live' in sys.argv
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
if LIVE:
    out='/home/claude/elasticlines/island/'
else:
    out='/home/claude/levels/site/levels/';os.makedirs('/home/claude/levels/site/island',exist_ok=True);shutil.copy('/home/claude/elasticlines/island/island-data.js','/home/claude/levels/site/island/')
os.makedirs(out,exist_ok=True);open(out+'index.html','w').write(s)
for k in('crescent','twins'):shutil.copy(f'/home/claude/levels/out/{k}.js',out)
print('levels built',out)
