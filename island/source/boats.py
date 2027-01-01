# boats: any shore you can see is a place to land, and they go under the bridges and the tracks. Runs last, island game only
F='/home/claude/elasticlines/island/index.html';s=open(F).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
# the map the game knows is as wide as the screen can show
R("const GS=1,GX=-24,GY=0,GW=148,GH=218,","const GS=1,GX=-56,GY=0,GW=212,GH=218,XA=GX+5,XB=GX+GW-5,")
R("if(x<-6||x>106||y<24||y>205)continue;let isl","if(x<XA||x>XB||y<3||y>214)continue;let isl")
R("v.x+k<122","v.x+k<XB");R("v.x-k>-22","v.x-k>XA")
R("return x<-22||x>122||y>214||onLand","return x<XA-1||x>XB+1||y>214||onLand")
R("(p.x<-21||p.x>121||p.y>213)","(p.x<XA||p.x>XB||p.y>213)");R("(cars[i].x<-21||cars[i].x>121||cars[i].y>213)","(cars[i].x<XA||cars[i].x>XB||cars[i].y>213)")
R("[clamp(x,-14,114),clamp(y,4,200)]","[clamp(x,XA+4,XB-4),clamp(y,4,210)]")
R("x=clamp(x,-14,114);y=clamp(y,40,190)","x=clamp(x,XA+4,XB-4);y=clamp(y,6,208)");R("if(a<-14||a>114||d>190)continue","if(a<XA+4||a>XB-4||d>208)continue")
R("craft=[],NP=36;","craft=[],NP=72;")
# boats are on the water: drawn before the bridges, tracks, trains and people. Once the sea is over everything they ride on top
i=s.index("  for(const v of craft){const L=Z[v.kind]*hs(v)/2,up=lift(v);");j=s.index("for(const p of people)if(p.st==='out'&&p.lw>0)dot(p,Z.dot*.95);shapes()",i);L=s[i:j];b=L.index('{')+1;assert L.rstrip().endswith('}')
s=s[:i]+"  for(const v of craft)if(!v.low)hull(v);"+s[j:]
R("\nfunction draw(){","\nfunction hull(v){"+L.rstrip()[b:]+"\nfunction draw(){")
R("  for(const e of crossings)if(ety[e]===3){span(e)}ribbons();","  ribbons();for(const v of craft){v.low=v.kind==='boat'&&!(evac&&HIGH&&blue(v.x,v.y)>-9);if(v.low)hull(v)}shapes();\n  for(const e of crossings)if(ety[e]===3){span(e)}ribbons();")
open(F,'w').write(s);print('boats')
# New York: the boats go under there too
F='/home/claude/nyc2/out/index.html';s=open(F).read()
i=s.index("  for(const v of craft){const L=Z[v.kind]*hs(v)/2,up=lift(v);");j=s.index("for(const p of people)if(p.st==='out'&&p.lw>0)dot(p,Z.dot*.95);shapes()",i);L=s[i:j];b=L.index('{')+1;assert L.rstrip().endswith('}')
s=s[:i]+"  for(const v of craft)if(!v.low)hull(v);"+s[j:]
R("\nfunction draw(){","\nfunction hull(v){"+L.rstrip()[b:]+"\nfunction draw(){")
R("ribbons();bake('decks',","ribbons();for(const v of craft){v.low=v.kind==='boat'&&!(evac&&HIGH&&blue(v.x,v.y)>-9);if(v.low)hull(v)}shapes();bake('decks',")
open(F,'w').write(s);print('boats ny')
