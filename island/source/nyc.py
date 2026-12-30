"""The same disasters on the full New York map. New York's flood checks are first written the island's way, then the shared patch from levels.py is applied, then the few things that differ are set back."""
import re,json
F='/home/claude/nyc2/out/index.html';s=open(F).read();assert 'DINFO' not in s
def R(a,b,n=1):
    global s
    if a in SKIP:return
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
SKIP={"if(s.y>front+4&&s.L.some(q=>q.on))S.push","'The water took"}
src=open('/home/claude/levels/levels.py').read()
hp=re.search(r'<h2>Get them to New Jersey</h2>(.*?)<p><b>Holdouts',s,re.S).group(1)
LV={'nyc':dict(name='New York',place='New York',sea='The water is coming up the harbor.',go='Get everyone to New Jersey.',flood=390,f=[2,212],help=hp)}
i=s.index('<script src="nyc-data.js"');s=s[:i]+'<script>const LEVELS='+json.dumps(LV,ensure_ascii=False).replace('</','<\\/')+",LID='nyc',LEVEL=LEVELS[LID];document.title='Evacuate: '+LEVEL.name;</script>\n"+s[i:]
R('<h2>Get them to New Jersey</h2>'+hp,'<h2 id="hTitle"></h2><div id="hWays"></div>')
R("time:600","time:300");R("flood:390","flood:LEVEL.flood");R("2+212*k","LEVEL.f[0]+LEVEL.f[1]*k")
for a,b in(("dp(t.cars[1].y)<front","t.cars[1].y<front"),("evac&&dp(q.st.y)<front+4","evac&&q.st.y<front+4"),("!evac||dp(q.st.y)>front+4","!evac||!bad(q.st.x,q.st.y,4)"),("dp(q0.y)<front+2&&q0.y>q1.y&&","q0.y<front+2&&q0.y<q1.y&&"),("dp(NY[v.pick.node])>front","NY[v.pick.node]>front"),("s.best<1e8&&dp(s.y)>front+4)S","s.best<1e8&&!bad(s.x,s.y,4))S"),("s.node===n&&dp(s.y)>front+4","s.node===n&&s.y>front+4"),("evac&&dp(s.y)<front+4","evac&&s.y<front+4"),("dp(o.y)<front+4","o.y<front+4"),("dp(p.y)<front+6","p.y<front+8"),("dp(p.y)<front+4","p.y<front+5"),("dp(tmp.y)<front","tmp.y<front"),("dp(b.y0)<front","b.y1<front"),("dp(p.y)<front&&","p.y<front&&"),("dp(c.y)<front&&","c.y<front&&")):R(a,b)
R("'The water is coming up the harbor. Rub off the purple to let people go.':'The water is coming up the harbor. Get everyone to New Jersey.'","LEVEL.sea+' Rub off the purple to let people go.':LEVEL.sea+' '+LEVEL.go")
R('SCORES={"url": "https','SCORES={"url":LID===\'manhattan\'&&"https')
R("const url=location.origin+location.pathname","const url=location.origin+location.pathname+(LID==='manhattan'?'':'?level='+LID)")
# the level button, the same as the island's
for k in("i=s.index('<div id=\"mode\"')","R('/* folded tools */'","R(\"function setMode(on,quiet)\"","R(\"$('mode').hidden=true;\""):
    a=src.index(k);exec(src[a:src.index('\n',a)])
a=src.index("# ---------- disasters");blk=src[a:src.index("if LIVE:\n    out=",a)]
DISASTERS=True
blk=blk.replace("    PLAIN={","    PLAIN={'nyc':LV['nyc']['help'].split('</p>',1)[1],",1);exec(blk)
# a rider whose stop is gone gets off at the next one
R("r.goal&&!r.goal.L.some(q=>q.l===l&&q.on))){","r.goal&&(bad(r.goal.x,r.goal.y,4)||!r.goal.L.some(q=>q.l===l&&q.on)))){")
# where many lines cross, their wobbles add up: keep the total gentle
R("o.x+=x.ax*w;o.y+=x.ay*w}return o}","rx+=x.ax*w;ry+=x.ay*w}const m=hyp(rx,ry),c=Z.tW*.8;if(m>0){const k=c*Math.tanh(m/c)/m;o.x+=rx*k;o.y+=ry*k}return o}");R("function ripple(l,s,o){","function ripple(l,s,o){let rx=0,ry=0;")
# back to New York's own numbers and directions
R("time:DI.time||300","time:600");R("(q0.y<front+2&&q0.y<q1.y||","(dp(q0.y)<front+2&&q0.y>q1.y||");R("if(b.y1<front||b.crush","if(dp(b.y0)<front||b.crush")
R("LID==='manhattan'&&DID==='flood'&&\"https","DID==='flood'&&\"https");R("(LID==='manhattan'&&DID==='flood'?'':'?level='+LID+'&d='+DID)","(DID==='flood'?'':'?d='+DID)")
R("location.search='?level='+l+'&d='+d","location.search='?d='+d");R("#ui #maps,#ui #dangers{","#ui #maps{display:none!important}#ui #dangers{")
R("The sea is coming from the north, and then from the south.","The sea is coming up the harbor, and then from the north.");R("The first comes from the north. After two minutes a second comes from the south.","The first comes up the harbor from the south. After four minutes a second comes down from the north.")
R("some time in the first two minutes","some time in the first few minutes");R("Most die within a minute or so.","Most die within a couple of minutes.");R("'Get them off '+LEVEL.place","DID==='flood'?'Get them to New Jersey':'Get them out of New York'")
left_=[m for m in re.findall(r".{40}dp\([a-zA-Z0-9.\[\]]+\)[<>]front.{10}",s)];print('flood checks left:',left_)
open(F,'w').write(s);print('New York has the disasters')
