# the daily puzzle: ?daily opens today's real place. Everyone gets the same map, the same disaster and the same start. Play as often as you like, your best counts. Runs after south.py
F='/home/claude/elasticlines/island/index.html';s=open(F).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
i=s.index("<script>const LEVELS={")
s=s[:i]+'''<script src="daily/days.js?v=BUILDID"></script>
<script>/* today, by the clock in New York. If the list ever runs out, it starts again from the first map.
Until release (DAYS.preview) the plain link and the daily both deal a random map on every refresh, and none comes back until all have been seen. ?map=5 opens one on purpose */
{const q=new URLSearchParams(location.search),bare=!q.has('level')&&!q.has('d');if(window.DAYS&&(q.has('daily')||q.has('map')||DAYS.preview&&bare)){const t=new Intl.DateTimeFormat('en-CA',{timeZone:'America/New_York',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date()),N=DAYS.maps.length;let n=Math.max(0,Math.round((Date.parse(t)-Date.parse(DAYS.first))/864e5));window.TODAY=t;
if(q.has('map')){n=Math.max(0,Math.min(N-1,(+q.get('map')||1)-1));window.DEALT=true}else if(DAYS.preview){window.DEALT=true;let pin=null;try{pin=sessionStorage.getItem('evac-pin');sessionStorage.removeItem('evac-pin')}catch(e){}if(pin!==null){n=+pin;window.PINNED=true}else{let L=[],last=-1;try{const o=JSON.parse(localStorage.getItem('evac-deal')||'{}');L=(o.left||[]).filter(k=>k<N);last=o.last}catch(e){}if(!L.length){L=DAYS.maps.map((_,k)=>k);for(let k=N-1;k>0;k--){const r=Math.random()*(k+1)|0;[L[k],L[r]]=[L[r],L[k]]}if(L[0]===last)L.push(L.shift())}n=L.shift();try{localStorage.setItem('evac-deal',JSON.stringify({left:L,last:n}))}catch(e){}}}
window.DAYNO=n+1;document.write('<script src="daily/'+DAYS.maps[n%N]+'.js?v=BUILDID"><\\/script>')}}</script>
'''+s[i:]
R("LID=(q=>LEVELS[q]?q:'manhattan')(new URLSearchParams(location.search).get('level'))","DAY=window.DAILY||null,LID=DAY?(LEVELS.daily=DAY.level,LEVELS.daily.name='Daily '+DAYNO+' · '+DAY.level.short,'daily'):(q=>LEVELS[q]?q:'manhattan')(new URLSearchParams(location.search).get('level'))")
R("SUR=new URLSearchParams(location.search).get('d')==='surprise',DID=(q=>{","SUR=!DAY&&new URLSearchParams(location.search).get('d')==='surprise',DID=DAY?DAY.d:(q=>{")
R("document.write('<script src=\"'+LEVEL.data","if(!DAY)document.write('<script src=\"'+LEVEL.data")
i=s.index("PLAINS={");R("DI=DINFO[DID];","DI=DINFO[DID];if(DAY)PLAINS.daily=LEVEL.help;")
R("if(DNOW.start)DNOW.start();","if(DNOW.start){if(DAY){const M=Math.random;let z=DAYNO*7919+17;Math.random=()=>{z=(z+0x6D2B79F5)|0;let t=Math.imul(z^z>>>15,1|z);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};try{DNOW.start()}finally{Math.random=M}}else DNOW.start()}")
R("const BEAST=(()=>{const q=new URLSearchParams(location.search).get('beast'),","const BEAST=(()=>{const q=DAY?(DAYNO%2?'crab':'kraken'):new URLSearchParams(location.search).get('beast'),")
R("MAPID=(LID==='manhattan'?'island':LID)+(DID==='flood'?'':'-'+DID)","MAPID=DAY?'daily':(LID==='manhattan'?'island':LID)+(DID==='flood'?'':'-'+DID)")
R("location.pathname+(LID==='manhattan'&&DID==='flood'?","location.pathname+(DAY?'?daily':LID==='manhattan'&&DID==='flood'?")
R("return`Evacuate: I saved ${p}%","return`Evacuate${DAY?' daily '+DAYNO:''}: I saved ${p}%")
# the picker: today's puzzle on top. In it, the disaster is not yours to choose
R("{const go=(l,d)=>{location.search='?level='+l+'&d='+d}","{if(DAY)$('dangers').style.display='none';else{const b=document.createElement('button');b.textContent='Daily puzzle';b.id='dayB';b.onclick=()=>{location.search='?daily'};$('levels').prepend(b)}const go=(l,d)=>{location.search='?level='+l+'&d='+(DAY?'flood':d)}")
R("for(const k in S){const b=document.createElement('button');b.textContent=S[k].name;","for(const k in S){const b=document.createElement('button');b.textContent=k==='daily'?'Daily puzzle':S[k].name;if(k==='daily')b.id='dayB';")
R("</style>","#ui #dayB{grid-column:1/-1;min-height:44px}#mine{margin:6px 0 0;text-align:center}</style>")
# your own best today, kept on this phone
R('<div id="track"><div id="bar"></div></div>','<div id="track"><div id="bar"></div></div><p id="mine" hidden></p>')
R("DIAL.finale(goal0-safe,S,()=>{$('result').hidden=false})}showScores()","DIAL.finale(goal0-safe,S,()=>{$('result').hidden=false})}if(DAY){let b=p;try{b=Math.max(p,+localStorage.getItem('evac-day-'+TODAY)||0);localStorage.setItem('evac-day-'+TODAY,b)}catch(e){}$('mine').textContent=b>p?`Your best today is ${b}%.`:'That is your best today.';$('mine').hidden=false}showScores()")
# a dealt map keeps no scores: everyone would be on a different map. Play again and Start over keep the map you have
R("MAPID=DAY?'daily':","MAPID=DAY?'daily':");R('const SCORES={"url":','const SCORES={"url":!window.DEALT&&')
R("if(DAY){let b=p;","if(DAY&&!window.DEALT){let b=p;")
R("location.pathname+(DAY?'?daily':","location.pathname+(DAY?(window.DEALT?'?map='+DAYNO:'?daily'):")
R("$('replay').onclick=()=>location.reload()","const redo0=()=>{if(window.DEALT)try{sessionStorage.setItem('evac-pin',DAYNO-1)}catch(e){}location.reload()};$('replay').onclick=redo0")
R("$('again').onclick=()=>location.reload()","$('again').onclick=redo0")
open(F,'w').write(s);print('daily')
