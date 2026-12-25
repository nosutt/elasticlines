import re
o=open('/home/claude/elasticlines/nyc/index.html').read()
h=o[:o.index('<script src="nyc-data.js">')]
h=re.sub(r'<title>.*?</title>','<title>Evacuate: the island</title>',h)
h=re.sub(r'<meta name="description"[^\n]*\n','<meta name="description" content="Evacuate, a hand-inked map game. One small island, two bridges, two tunnels, and the sea coming from the north.">\n',h)
h=re.sub(r'<!-- Map data.*?-->\n','',h)
h=h.replace('aria-label="A moving ink map of New York City"','aria-label="A moving ink map of an island city"').replace('Drawing New York','Drawing the island').replace("<b>Hurricane warning</b>Leave the city now.","<b>The sea is rising</b>Leave the island now.")
h=h.replace('</style>','''#top{flex-direction:column;align-items:flex-end;justify-content:flex-start;gap:5px}
#ui #top button{min-height:36px;padding:5px 11px;font-size:14px}
#legend{position:absolute;left:8px;top:max(10px,env(safe-area-inset-top));display:grid;gap:3px;justify-items:start}
#ui #legend button{display:flex;align-items:center;gap:7px;min-height:30px;min-width:103px;padding:3px 9px 4px 8px;font-size:14px;line-height:1.1;text-align:left;white-space:nowrap;pointer-events:auto}
#ui #legend button[aria-pressed="true"]{background:#F1E7D2;color:#17110F}
#ui #legend button[aria-pressed="false"]{background:#D8D0C0;color:#5A5148;border-color:#8E867B}
#ui #legend button[aria-pressed="false"] svg{opacity:.55}
#ui #legend #allLines{background:#17110F;color:#F6EEDD;border-color:#17110F;justify-content:center}
#ui #clock button{width:46px;font-size:16px}#ui #clock #pause{width:52px}#clock{gap:5px!important}
#help{position:absolute;inset:0;display:grid;place-items:center;padding:16px;background:rgba(23,17,15,.45);pointer-events:auto}#help[hidden]{display:none}
#help>div{background:#F1E7D2;border:1.5px solid #17110F;border-radius:12px;padding:18px 18px 16px;max-width:340px;font-size:16px;line-height:1.36}
#help h2{margin:0 0 8px;font-size:23px;line-height:1.15}#help p{margin:0 0 9px}#ui #go{display:block;width:100%;min-height:48px;margin-top:14px;font-size:18px;background:#B4182E;color:#FFF6E6}
#warn{top:44%;padding:14px 16px}
</style>''',1)
h=h.replace('<div id="warn"','<div id="legend" role="group" aria-label="Train lines"><button id="allLines">Stop none</button></div>\n<div id="warn"')
h=re.sub(r'<button id="again" hidden>','<button id="again">',h)
h=h.replace('<button id="whole"','<button id="how">How to play</button><button id="whole"')
i=h.index('<button data-speed="0"');j=h.index('</div>',i)
h=h[:i]+'<button id="pause" aria-label="Pause"></button><button data-speed="1">1×</button><button data-speed="2">2×</button><button data-speed="4">4×</button>'+h[j:]
k=h.index('<div id="err">')
helpbox='''<div id="help" hidden role="dialog" aria-label="How to play"><div><h2>Get them off the island</h2><p>The sea comes from the north. Everyone runs for the nearest way out, and that jams it.</p><p><b>Bridges and tunnels.</b> Cars and people together crawl. Give each one to people (No cars) or to cars (No walkers). Red means jammed, green means moving. A good first move: No cars on all four.</p><p><b>Trains.</b> The list on the left turns stops on and off. People run to stations that are on.</p><p><b>Ferries.</b> Drag the circle to where people wait and the diamond to the closest shore. A short trip saves more.</p><p>Save the north first. It floods first.</p><button id="go">Play</button></div></div>'''
u=h.rindex('</div>',0,k);h=h[:u]+helpbox+h[u:]
js=open('/home/claude/isl/core.js').read()+open('/home/claude/isl/draw.js').read()
open('/home/claude/elasticlines/island/index.html','w').write(h+'<script src="island-data.js"></script>\n<script>\n'+js+'\n</script>\n</body>\n</html>\n')
