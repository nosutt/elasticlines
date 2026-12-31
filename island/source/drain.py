# the red is water: it sloshes, runs down the walls and drains away. Tap outside anything to close it. No Whole map button. Runs last.
import re
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    def R(a,b,n=1):
        global s
        assert s.count(a)==n,(F,a[:80],s.count(a));s=s.replace(a,b)
    R("float k=ink(w.y-B.z+rag(w,1.6))*hot;c=mix(c,red,k);",r"""float H9=%s,th=boil*.36+B.x*19.,sf=B.z+H9*(.62*sin(w.x*(.62/H9)+th)+.26*sin(w.x*(1.55/H9)-th*1.6)+.30*dab(vec2(w.x/34.+boil*.006,B.x*7.)).b),dp=w.y-sf,k=smoothstep(-.08*H9,.22*H9,dp)*hot;
/* a thin wet film just above the surface, gone in a moment */
float run=dab(vec2(w.y/80.-boil*.003,w.x/26.+B.x*3.)).b,film=step(dp,.1*H9)*exp(-max(-dp,0.)/(H9*(1.5+.9*run)))*.40*hot;c=mix(c,mix(red,vec3(.93,.72,.70),.45),film*(1.-k));c=mix(c,red,k);
/* thicker at the surface and settling to the bottom, with the light rolling through it */
c=PAPER*pow(clamp(c/PAPER,.02,1.),vec3(1.+k*(.95*exp(-max(dp,0.)/(.40*H9))+.30*smoothstep(0.,14.*H9,dp)+.30*exp(-max(dp,0.)/(3.*H9))*dab(vec2(w.x/20.+boil*.009,w.y/12.-boil*.006)).b)));"""%('.80' if not ny else '.70'))
    # the level falls smoothly, and swings past a little like water does
    R("b.line=b.y0+(1-b.n/b.n0)*(b.y1-b.y0)}","}")
    R("function runEvac(dt){evT+=dt;","function runEvac(dt){evT+=dt;for(const b of homes){const lt=b.gone||b.n<=0?b.y1+1.6:b.y0+(1-b.n/(b.n0||1))*(b.y1-b.y0)+(b.n>=b.n0?-1.5:0);if(b.line===undefined||!(b.lw)){b.line=lt;b.lv=0;b.lw=1}else{b.lv+=((lt-b.line)*5-b.lv*2.6)*dt;b.line+=b.lv*dt}}")
    R("b.line+(b.n>0?-.3:2)","b.line")
    i=s.index("function clockRing(");j=s.index("function clocks(){",i);s=s[:i]+"/* time left at a closed building: a red blot that shrinks to nothing */\nfunction clockRing(x,y,r,t,b){const f=clamp(t/(b.wait0=b.wait0||t),0,1);disc(x,y,r*.98*Math.sqrt(f),t<20&&boil%6<3?INK.gate:INK.red,.36)}\n"+s[j:]
    X=s.index("function clocks(){");Y=s.index("ribbons();",X);s=s[:Y]+"shapes();"+s[Y+len("ribbons();"):]
    # buttons
    R('<button id="whole" hidden>Whole map</button>','');i=s.index("const zoomed=()=>{");j=s.index("dirty=true};",i)+len("dirty=true};");s=s[:i]+"const zoomed=()=>{};"+s[j:]
    s=s.replace("The ring and clock on","The shrinking red spot and clock on")
    R("let warned=false;ready=1;\n","""let warned=false;ready=1;
/* tap outside of anything that is open and it closes */
{const lv=$('levels'),pk=$('pick'),shut2=t=>{if(!(t&&$('legend').contains(t))&&$('trainsBtn').getAttribute('aria-expanded')==='true')trainsOpen(false);if(!(t&&$('tools').contains(t))&&!tool&&$('toolsBtn').getAttribute('aria-expanded')==='true')toolsOpen(false);if(lv&&!lv.hidden&&!(t&&(lv.contains(t)||pk&&pk.contains(t)))){lv.hidden=true;pk&&pk.setAttribute('aria-expanded',false)}};
document.addEventListener('pointerdown',e=>shut2(e.target),true);$('help').addEventListener('click',e=>{if(!$('help').firstElementChild.contains(e.target))help(false)});addEventListener('keydown',e=>{if(e.key==='Escape'){if(!$('help').hidden)help(false);shut2(null)}})}
""")
    open(F,'w').write(s)
print('drain')
