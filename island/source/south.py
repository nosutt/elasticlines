# the sea can come from the bottom of the map too, so every map can keep north at the top. Runs after hook.py
F='/home/claude/elasticlines/island/index.html';s=open(F).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
R("DP=BIG?dp:y=>y,","UP=!!LEVEL.south,SB=LEVEL.south||0,DP=BIG?dp:UP?y=>SB-y:y=>y,")
R("FWD=()=>BIG?-1:1","FWD=()=>BIG||UP?-1:1")
R("q0.y<front+2&&q0.y<q1.y||","DP(q0.y)<front+2&&DP(q0.y)<DP(q1.y)||")
R("if(b.y1<front||b.crush","if((UP?DP(b.y0):b.y1)<front||b.crush")
R("if(fY(t)>b.y0-1)","if(fY(t)>(LEVEL.south?LEVEL.south-b.y1:b.y0)-1)")
R("tide(w,front-w.y+dab","tide(w,front-${LEVEL.south?'('+LEVEL.south.toFixed(1)+'-w.y)':'w.y'}+dab")
R("l=(BIG?y-LO+6:HI+6-y)","l=(BIG||UP?y-LO+6:HI+6-y)")
R("A second wave is coming from the ${BIG?'north':'south'}.","A second wave is coming from the ${BIG||UP?'north':'south'}.")
R("DI=DINFO[DID];","DI=DINFO[DID];if(LEVEL.south&&DID==='waves')for(const k of['sea','help'])DI[k]=DI[k].replace(/north|south/g,m=>m==='north'?'south':'north');")
# maps cut from the world already have real land past the edge of the screen, and carry their own shorelines
R("const FAR=(()=>{const X=","const FAR=LEVEL.real?MAP.land.map(g=>({...g,o:0})):(()=>{const X=")
i=s.index("{const k=.17;for(const g of FAR)");j=s.index("\n",i);w=s[i:j]
s=s[:j]+"\nconst RIM=(MAP.shore||[]).map(q=>({p:q.p,hole:q.h}));"+w.replace("of FAR","of RIM")+s[j:]
R("for(const g of FAR)if(!g.o)","for(const g of MAP.shore?RIM:FAR)if(!g.o)")
R("for(const g of FAR){if(g.or===undefined)","for(const g of MAP.shore?RIM:FAR){if(g.or===undefined)")
R("g.or=a>0?1:-1}ribbon(","g.or=(a>0?1:-1)*(g.hole?-1:1)}ribbon(")
open(F,'w').write(s);print('south')
