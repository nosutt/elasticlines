# tucks the train list and the tools away: a Trains button top left, a Tools button beside Circle. Runs last, on both games
CSS='''/* folded tools */
#ui #legend #trainsBtn{min-height:36px;padding:5px 11px;font-size:14px;gap:7px;justify-self:start;background:#F1E7D2;color:#17110F;border-color:#17110F}#ui #legend #trainsBtn[aria-expanded="true"]{background:#17110F;color:#F6EEDD}
#legend:not(.open)>button:not(#trainsBtn){display:none!important}
#ui #crowd{display:flex;gap:7px}#ui #crowd button{flex:1 1 auto;min-width:0;min-height:48px;white-space:nowrap}#ui #crowd #toolsBtn{flex:0 0 auto;padding:6px 13px}
#ui #crowd:has(#shelter) button{padding:6px 7px;font-size:14px;gap:6px}
#tools:not(.open){display:none}#ui #tools #shelter{grid-column:1/-1;display:flex;align-items:center;justify-content:center;gap:8px;min-height:44px;font-size:15px}
#low{grid-template-columns:minmax(0,1fr)}#tools{grid-template-columns:repeat(4,minmax(0,1fr))}@media(max-width:350px){#ui #crowd:has(#shelter) button,#ui #crowd #toolsBtn{font-size:12.5px;gap:4px;padding:6px 6px}#ui #crowd svg:not(.chev),#ui #crowd #shelter i{display:none}}
.chev{flex:none;transition:none}[aria-expanded="true"]>.chev{transform:rotate(180deg)}
</style>'''
CH='<svg class="chev" width="11" height="8" viewBox="0 0 11 8" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="%s"/></svg>'
JS='''/* the drawers: trains top left, tools at the bottom. A touch on the map closes them */
const ROAD={close:'Close road',nocars:'No cars',nowalk:'No walkers',gate:'Timed gate'},opened=(el,b,on)=>{el.classList.toggle('open',on);b.setAttribute('aria-expanded',on)};
function trainsOpen(on){opened($('legend'),$('trainsBtn'),on)}function toolsOpen(on){opened($('tools'),$('toolsBtn'),on)}
function named(){const r=ROAD[tool];$('toolsName').textContent=r||'Tools';$('toolsBtn').setAttribute('aria-pressed',!!r);$('toolsBtn').setAttribute('aria-label',r?r+' is on. Turn it off':'Tools');$('toolsBtn').classList.toggle('on',!!r);$('toolsBtn').querySelector('path').setAttribute('d',r?'M2 1l7 6M9 1l-7 6':'M1.5 6l4-4 4 4')}
/* while it is calm, Shelter in place sits beside Circle. In the evacuation it waits with the tools, unless it is on */
function dock(){const s=$('shelter'),to=evac&&!shelter?$('tools'):$('crowd');if(s.parentNode!==to)to.prepend(s)}
$('trainsBtn').onclick=()=>{const on=!$('legend').classList.contains('open');toolsOpen(false);trainsOpen(on)};
$('toolsBtn').onclick=()=>{if(ROAD[tool]){pick(tool);return}const on=!$('tools').classList.contains('open');trainsOpen(false);toolsOpen(on)};
cv.addEventListener('pointerdown',()=>{trainsOpen(false);toolsOpen(false)},true);
'''
def fold(f):
    s=open(f).read();assert 'folded tools' not in s
    def R(a,b):
        nonlocal s;assert s.count(a)==1,(f,s.count(a),a[:80]);s=s.replace(a,b)
    R('</style>',CSS)
    R('aria-label="Train lines"><button id="allLines">','aria-label="Train lines"><button id="trainsBtn" aria-expanded="false">Trains'+CH%'M1.5 2l4 4 4-4'+'</button><button id="allLines">')
    a=s.index('<div id="crowd">');t=s.index('<div id="tools">');e=s.index('</div></div><div id="result"')
    crowd,tools=s[a:t].rstrip(),s[t:e]+'</div>\n';assert crowd.endswith('</div>')
    crowd=crowd[:-6]+'<button id="toolsBtn" aria-expanded="false" aria-controls="tools" aria-label="Tools"><span id="toolsName">Tools</span>'+CH%'M1.5 6l4-4 4 4'+'</button></div>\n'
    s=s[:a]+crowd+s[e+6:]
    R('<p id="beat" hidden></p>','<p id="beat" hidden></p>'+tools)
    R("function setMode(on,quiet)",JS+"function setMode(on,quiet)")
    R("b.dataset.tool===tool);cv.style.cursor=tool?","b.dataset.tool===tool);named();if(tool)toolsOpen(false);cv.style.cursor=tool?")
    R("const shelterBtn=()=>{","const shelterBtn=()=>{dock();toolsOpen(false);")
    R("const showClock=()=>{","const showClock=()=>{dock();")
    R("$('evacuate').onclick=()=>{newRun();","$('evacuate').onclick=()=>{trainsOpen(false);toolsOpen(false);newRun();")
    R("<p><b>Panic.</b>","<p><b>Trains.</b> The button at the top left chooses which lines stop.</p><p><b>Tools.</b> Close a road, keep cars or people off it, or put a timed gate on it. Shelter in place moves in here when the evacuation starts.</p><p><b>Panic.</b>")
    # with Circle on, a drag that starts right on a boat, a chopper or an end of its route moves it. A plain tap there still sends the crowd
    R("if(tool&&!touches.size){drawing=","if(tool==='circle'&&!touches.size&&!held){const h=under(x,y),p=h&&(h.part==='a'?h.v.A:h.part==='b'?h.v.B:h.part==='craft'&&[h.v.x,h.v.y]);if(p&&hyp(p[0]-x,p[1]-y)<px(16)){h.id=e.pointerId;h.circ=true;h.cx=e.clientX;h.cy=e.clientY;take(h,x,y);return}}\n  if(tool&&!touches.size&&!held){drawing=")
    # a finger that curls round was drawing a circle after all: put the boat back and carry on as a circle
    R("function carry(e){","function curls(h,x,y){const P=h.trail=h.trail||[[h.x0,h.y0]],l=P[P.length-1];if(hyp(x-l[0],y-l[1])<px(7))return false;P.push([x,y]);const n=P.length;if(n>2){const a=P[n-3],b=P[n-2],c=P[n-1],u=b[0]-a[0],w=b[1]-a[1],s=c[0]-b[0],t=c[1]-b[1];h.turn=(h.turn||0)+Math.atan2(u*t-w*s,u*s+w*t)}return Math.abs(h.turn||0)>2.6}\nfunction unhold(e){const h=held,v=h.v;held=null;sel=null;if(h.moved){[v.A,v.B,v.via]=h.save;v.path=routeOf(v,[v.A,...v.via,v.B])}drawing=h.trail;tapStart={x:h.cx,y:h.cy};touches.set(e.pointerId,P2(e));grab();dirty=true}\nfunction carry(e){if(held.circ&&curls(held,...world(e)))return unhold(e);")
    R("if(h.moved)letGo();else{held=null;","if(h.moved)letGo();else if(h.circ){held=null;sel=null;if(n==='pointerup'){const q=world(e);lasso([q],q[0],q[1])}}else{held=null;")
    R("<b>Ferries and helicopters.</b>","<b>Ferries and helicopters.</b> You can move these while Circle is on.")
    # the scroll wheel pressed down moves the map, whatever tool is on. It never draws, taps or picks anything up
    R("cv.addEventListener('pointerdown',e=>{cv.setPointerCapture(e.pointerId);const o=","""{let pan=null;const own=e=>{e.preventDefault();e.stopImmediatePropagation()},end=e=>{if(!pan)return;pan=null;cv.style.cursor=pan0;own(e)};let pan0='';
cv.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'||e.button!==1)return;own(e);cv.setPointerCapture(e.pointerId);pan=XY(e);pan0=cv.style.cursor;cv.style.cursor='grabbing'},true);
cv.addEventListener('pointermove',e=>{if(!pan)return;if(!(e.buttons&4))return end(e);own(e);const q=XY(e);cam.x-=(q[0]-pan[0])/scale;cam.y-=(q[1]-pan[1])/scale;pan=q;setCam();dirty=true},true);
for(const n of['pointerup','pointercancel'])cv.addEventListener(n,end,true);for(const n of['mousedown','auxclick'])cv.addEventListener(n,e=>{if(e.button===1)e.preventDefault()})}
cv.addEventListener('pointerdown',e=>{cv.setPointerCapture(e.pointerId);const o=""")
    # a saved copy of the page checks for a newer one and moves to it, once
    i=s.index('<style');s=s[:i]+"""<script>(b=>{if(!/^\\d+$/.test(b)||!/^http/.test(location.protocol))return;fetch('version.txt?t='+Date.now(),{cache:'no-store'}).then(r=>r.ok?r.text():b).then(v=>{v=v.trim();const q=new URLSearchParams(location.search);if(/^\\d+$/.test(v)&&+v>+b&&q.get('v')!==v&&!(window.G&&G.evac)){q.set('v',v);location.replace(location.pathname+'?'+q)}}).catch(()=>{})})('BUILDID')</script>\n"""+s[i:]
    # trains waiting on each other at crossings: whoever has stood still for a few seconds goes, so nothing locks up
    R("  for(const x of l.X){const d=(x.s-p.s)*p.d;if(d<-len","  if(t.v<.2)t.jam=(t.jam||0)+dt;else t.jam=Math.max(0,(t.jam||0)-dt*.5);if(t.jam>2.2){t.jam=0;t.free=3.2}if(t.free>0)t.free-=dt;else for(const x of l.X){const d=(x.s-p.s)*p.d;if(d<-len")
    # nothing opens by itself: the instructions wait behind How to play
    import re
    s,n=re.subn(r"say\('Try the controls while it is calm\.',6\);\{let seen=true;.*?help\(true\)\}","/* calm */",s);assert n==1,f
    s,n=re.subn(r"help\(false\);try\{localStorage\.setItem\('evac-[a-z]+-help','1'\)\}catch\(e\)\{\}","help(false)",s);assert n==1,f
    open(f,'w').write(s);print('folded',f)
if __name__=='__main__':
    for f in('/home/claude/nyc2/out/index.html','/home/claude/elasticlines/island/index.html'):fold(f)
