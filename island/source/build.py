import re
o=open('/home/claude/elasticlines/nyc/index.html').read()
h=o[:o.index('<script src="nyc-data.js">')]
h=re.sub(r'<title>.*?</title>','<title>Evacuate: the island</title>',h)
h=re.sub(r'<meta name="description"[^\n]*\n','<meta name="description" content="Evacuate, a hand-inked map game. One small island, two bridges, two tunnels, and the sea coming from the north.">\n',h)
h=re.sub(r'<!-- Map data.*?-->\n','',h)
h=h.replace('aria-label="A moving ink map of New York City"','aria-label="A moving ink map of an island city"').replace('Drawing New York','Drawing the island').replace("<b>Hurricane warning</b>Leave the city now.","<b>The sea is rising</b>Leave the island now.")
h=h.replace('</style>','''#top{justify-content:flex-end;gap:8px}
#legend{position:absolute;left:8px;top:max(10px,env(safe-area-inset-top));display:grid;gap:4px;justify-items:start}
#ui #legend button{display:flex;align-items:center;gap:7px;min-height:33px;min-width:103px;padding:4px 9px 4px 8px;font-size:14px;line-height:1.1;text-align:left;white-space:nowrap;pointer-events:auto}
#ui #legend button[aria-pressed="true"]{background:#F1E7D2;color:#17110F}
#ui #legend button[aria-pressed="false"]{background:#D8D0C0;color:#5A5148;border-color:#8E867B}
#ui #legend button[aria-pressed="false"] svg{opacity:.55}
#ui #legend #allLines{background:#17110F;color:#F6EEDD;border-color:#17110F;justify-content:center}
#warn{top:44%;padding:14px 16px}
</style>''',1)
h=h.replace('<div id="warn"','<div id="legend" role="group" aria-label="Train lines"><button id="allLines">Stop none</button></div>\n<div id="warn"')
js=open('/home/claude/isl/core.js').read()+open('/home/claude/isl/draw.js').read()
open('/home/claude/elasticlines/island/index.html','w').write(h+'<script src="island-data.js"></script>\n<script>\n'+js+'\n</script>\n</body>\n</html>\n')
