import re
o=open('/home/claude/elasticlines/nyc/index.html').read()
h=o[:o.index('<script src="nyc-data.js">')]
h=re.sub(r'<title>.*?</title>','<title>Evacuate: the island</title>',h)
h=re.sub(r'<meta name="description"[^\n]*\n','<meta name="description" content="Evacuate, a hand-inked map game. One small island, two bridges, two tunnels, and the sea coming from the north.">\n',h)
h=re.sub(r'<!-- Map data.*?-->\n','',h)
h=h.replace('aria-label="A moving ink map of New York City"','aria-label="A moving ink map of an island city"').replace('Drawing New York','Drawing the island').replace("<b>Hurricane warning</b>Leave the city now.","<b>The sea is rising</b>Leave the island now.")
h=h.replace('</style>','''html,body{position:fixed;inset:0;overflow:hidden;overscroll-behavior:none;touch-action:none}#ui,#ui button{touch-action:none}#help>div{touch-action:pan-y;overscroll-behavior:contain}
#top{flex-direction:column;align-items:flex-end;justify-content:flex-start;gap:5px}
#ui #top button{min-height:36px;padding:5px 11px;font-size:14px}
#legend{position:absolute;left:8px;top:max(10px,env(safe-area-inset-top));display:grid;gap:3px;justify-items:start}
#ui #legend button{display:flex;align-items:center;gap:7px;min-height:30px;min-width:103px;padding:3px 9px 4px 8px;font-size:14px;line-height:1.1;text-align:left;white-space:nowrap;pointer-events:auto}
#ui #legend button[aria-pressed="true"]{background:#F1E7D2;color:#17110F}
#ui #legend button[aria-pressed="false"]{background:#D8D0C0;color:#5A5148;border-color:#8E867B}
#ui #legend button[aria-pressed="false"] svg{opacity:.55}
#ui #legend #allLines{background:#17110F;color:#F6EEDD;border-color:#17110F;justify-content:center}
#ui #clock button{width:46px;font-size:16px}#ui #clock #pause{width:52px}#clock{gap:5px!important}
#help{position:absolute;inset:0;display:grid;place-items:center;padding:16px;background:rgba(23,17,15,.45);pointer-events:auto}#help[hidden]{display:none}
#help>div{max-height:100%;overflow:auto;box-sizing:border-box;background:#F1E7D2;border:1.5px solid #17110F;border-radius:12px;padding:18px 18px 16px;max-width:340px;font-size:16px;line-height:1.36}
#help h2{margin:0 0 8px;font-size:23px;line-height:1.15}#help p{margin:0 0 9px}#ui #go{display:block;width:100%;min-height:48px;margin-top:14px;font-size:18px;background:#B4182E;color:#FFF6E6}
#ui #time{display:block;padding:6px 9px;font-size:23px;line-height:23px;white-space:nowrap;text-align:center;box-sizing:border-box}#ui #time small{display:inline;margin:0 0 0 8px}#ui #time small{display:inline-grid;vertical-align:middle;text-align:left;font-size:13px;line-height:14px;margin:0 0 0 7px}#ui #time{padding-top:4px;padding-bottom:4px}#time em{font-style:normal;font-weight:bold;color:#B4182E}#ui #mood{position:relative;display:block;width:100%;box-sizing:border-box;height:15px;margin:3px 0 0;border-radius:8px;background:#CFE3D2;border:1px solid #17110F;overflow:hidden;font:normal 11.5px/14px Georgia,serif}#mood b{position:absolute;left:0;top:0;bottom:0;background:#E0685C}#mood span{position:relative}
#mode{display:grid;grid-template-columns:1fr 1fr;border:1.5px solid #17110F;border-radius:10px;overflow:hidden;background:#F1E7D2;pointer-events:auto}#mode[hidden]{display:none}#ui #mode button{border:0;border-radius:0;min-height:40px;font-size:15px;padding:6px}#ui #mode button[aria-pressed="true"]{background:#17110F;color:#F6EEDD}
#result{position:absolute;inset:0;display:grid;place-items:center;padding:16px;background:rgba(23,17,15,.42);pointer-events:auto}#result[hidden]{display:none}
#result>div{box-sizing:border-box;width:100%;max-width:340px;background:#F1E7D2;border:1.5px solid #17110F;border-radius:12px;padding:20px 18px 16px;font-size:18px}#result h2{margin:0 0 14px;font-size:29px;line-height:1.12}
#track{height:14px;border-radius:7px;background:#B4182E;overflow:hidden;border:1.5px solid #17110F}#bar{height:100%;background:#13874A}
#result dl{margin:14px 0 16px;display:grid;grid-template-columns:1fr auto;row-gap:7px}#result dt,#result dd{margin:0}#result dd{font-variant-numeric:tabular-nums;font-weight:bold;text-align:right}
#ui #result button{display:block;width:100%;min-height:46px;font-size:17px}#result>div{max-height:100%;overflow:auto;touch-action:pan-y;overscroll-behavior:contain}#scores{border-top:1.5px solid #17110F;margin:0 0 14px;padding-top:11px}#scores[hidden],#enter[hidden]{display:none}#scores h3{margin:0 0 4px;font-size:20px}#say10{margin:0 0 7px;font-size:16px}#say10:empty{display:none}
#enter{display:flex;gap:8px;margin-bottom:9px}#ini{box-sizing:border-box;width:112px;height:46px;border:1.5px solid #17110F;border-radius:10px;background:#FFF9EC;color:#17110F;font:bold 25px/1 "Courier New",monospace;letter-spacing:7px;text-align:center;text-transform:uppercase;padding:0 0 0 7px}#ui #result #enter button{flex:1;width:auto;margin:0;background:#17110F;color:#F6EEDD}
#top10{list-style:none;margin:0;padding:0;font-size:16px}#top10 li{display:grid;grid-template-columns:27px 52px 50px 1fr;padding:3px 5px;font-variant-numeric:tabular-nums}#top10 li:only-child:not(:has(span)){display:block}#top10 li span:nth-child(2){font-weight:bold;letter-spacing:1px}#top10 li span:last-child{text-align:right}#top10 li.me{background:#F2C200;border-radius:6px}
#ui #replay{margin-bottom:8px}#ui #share{background:#B4182E;color:#FFF6E6;margin-bottom:8px}
#crowd{display:grid;grid-template-columns:1fr 1fr;gap:8px}#ui #crowd button{min-height:44px;padding:6px 8px;font-size:15px;line-height:1.15;display:flex;align-items:center;justify-content:center;gap:8px}
#ui #shelter i{width:16px;height:16px;border-radius:4px;background:#9A7FC0;border:1.5px solid #17110F;flex:none}#ui #shelter[aria-pressed="true"]{background:#7B5BA6;color:#fff}
#warn{top:44%;padding:14px 16px}
</style>''',1)
h=h.replace('<div id="warn"','<div id="legend" role="group" aria-label="Train lines"><button id="allLines">Stop none</button></div>\n<div id="warn"')
h=re.sub(r'<button id="again" hidden>','<button id="again">',h)
h=h.replace('<button id="whole"','<button id="how">How to play</button><button id="whole"')
i=h.index('<button data-speed="0"');j=h.index('</div>',i)
h=h[:i]+'<button id="pause" aria-label="Pause"></button><button data-speed="1">1×</button><button data-speed="2">2×</button><button data-speed="4">4×</button>'+h[j:]
k=h.index('<div id="err">')
helpbox='''<div id="help" hidden role="dialog" aria-label="How to play"><div><h2>Get them off the island</h2><p>The sea comes from the north. You decide who leaves, when, and which way.</p><p><b>Holdouts.</b> Churches, hospitals and schools won't leave with everyone else. They go much later, not long before the water reaches them, so keep a way out open. Hospital patients walk slowly.</p><p><b>Shelter in place.</b> Everyone stays home and the blocks turn purple. Rub the purple off with your finger to let people go, in any pattern you like. Turn it off to free everyone. Close to the end, some people leave without you.</p><p><b>Panic.</b> The bar under the clock. Too many people out at once and they shove, so trains and boats leave half empty. Keep some sheltered, or circle crowds, and it drops.</p><p><b>Circle a crowd.</b> Draw a circle around people and they take a color. Then tap anywhere to send them to that exact spot. They get on any boat, helicopter or train that stops beside them. You can circle several crowds.</p><p><b>Elastic lines.</b> Choose this before you evacuate. The lines start as they are. Pull one onto another station and it hooks there like a pin. Pull it off a station to let go. A longer line means a longer trip.</p><p><b>Bridges and tunnels.</b> Cars and people together crawl. Give each one to people or to cars.</p><p><b>Ferries and helicopters.</b> Each route has two ends. Drag the round end to where people get on. Drag the other end to where they get off.</p><button id="go">Play</button></div></div>'''
u=h.rindex('</div>',0,k);h=h[:u]+helpbox+h[u:]
h=h.replace('<div id="tools">','<div id="crowd"><button id="shelter" aria-pressed="false"><i></i>Shelter in place</button><button data-tool="circle" aria-pressed="false"><svg width="20" height="18" viewBox="0 0 20 18" aria-hidden="true"><ellipse cx="10" cy="9" rx="8.4" ry="7" fill="none" stroke="#F27A12" stroke-width="2.6" stroke-dasharray="5 2"/><circle cx="7.6" cy="8" r="1.9"/><circle cx="12" cy="10.6" r="1.9"/><circle cx="12.4" cy="6.4" r="1.9"/></svg>Circle a crowd</button></div>\n<div id="tools">')
i=h.index('<div id="low">')+len('<div id="low">');j=h.index('<button id="evacuate"')
h=h[:j]+'<div id="mode" role="group" aria-label="Kind of game"><button data-mode="fixed" aria-pressed="true">Fixed lines</button><button data-mode="elastic" aria-pressed="false">Elastic lines</button></div>\n'+h[j:]
k=h.index('<div id="help"')
h=h[:k]+'<div id="result" hidden role="dialog" aria-label="Result"><div><h2 id="pct"></h2><div id="track"><div id="bar"></div></div><dl><dt>Made it to shore</dt><dd id="rSafe"></dd><dt>Died</dt><dd id="rLost"></dd><dt>City population</dt><dd id="rAll"></dd></dl><div id="scores" hidden><h3>Today&#8217;s top 10</h3><p id="say10" aria-live="polite"></p><form id="enter" hidden><input id="ini" maxlength="3" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Your initials" placeholder="AAA"><button>Save</button></form><ol id="top10"></ol></div><button id="share">Share my score</button><button id="replay">Play again</button><button id="look">Look at the map</button></div></div>\n'+h[k:]
js=open('/home/claude/isl/core.js').read()+open('/home/claude/isl/draw.js').read()
open('/home/claude/elasticlines/island/index.html','w').write(h+'<script src="island-data.js"></script>\n<script>\n'+js+'\n</script>\n</body>\n</html>\n')
