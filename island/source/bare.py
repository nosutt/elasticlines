# no outlines anywhere: every thing is one shape of paint. Runs last.
import re
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    def R(a,b,n=1):
        global s
        assert s.count(a)==n,(F,a[:80],s.count(a));s=s.replace(a,b)
    def X(p,b,n=1):
        global s
        s,k=re.subn(p,b,s);assert k==n,(F,p[:80],k)
    # people
    i=s.index("if(p.sick){disc(p.x,p.y,r*1.3");j=s.index("else shape(p.x,p.y,c,q,",i)
    s=s[:i]+"if(p.sick)disc(p.x,p.y,r*1.18,SICK);else if(p.grp)disc(p.x,p.y,r*1.2,p.grp.ink);else if(p.slow)disc(p.x,p.y,r*1.12,PALE);"+s[j:]
    R("const DEAD=hex('#E0142C');","const DEAD=hex('#E0142C'),PALE=hex('#8C7B6E');")
    R("disc(x,y,r*1.32,INK.black);disc(x,y,r,p.sick","disc(x,y,r*1.14,p.sick")
    X(r"disc\(p\.x,p\.y,r\*1\.55,INK\.light,\.8\*a\);disc\(p\.x,p\.y,r\*1\.15,DEAD,a\)","disc(p.x,p.y,r*1.3,DEAD,a)")
    # stations: a soft pale pill with the line colours in it
    X(r"shape\(s\.x,s\.y,1,0,[^;]{0,90}INK\.dot,2\.95\);","");X(r"(shape\(s\.x,s\.y,1,0,[^;]{0,90}INK\.light),\.6\);",r"\1,.93);")
    # bridges, shores
    i=s.index("function span(e){");j=s.index("ribbon(q,px(1.7),INK.shore,.9)}",i)+len("ribbon(q,px(1.7),INK.shore,.9)}");s=s[:i]+"function span(e){ribbon(eP[e],eh[e]*2,INK.deck,.80)}"+s[j:]
    if not ny:R("for(const g of FAR)ribbon(g.o,px(1.3),[.60,.72,.70],.6);mark();","")
    else:R("bake('edge',()=>{for(const g of FAR)ribbon(g.o,px(1.5),INK.shore,.5)});","")
    # clocks, groups, routes
    X(r"ribbon\(P,w\+px\(2\),INK\.light,\.9\);","")
    R("ribbon(g.poly,px(g===active?7:5),INK.black,.85*a);","");R("ribbon(g.poly,px(g===active?4:2.6),g.ink,a)","ribbon(g.poly,px(g===active?5:3.4),g.ink,a)")
    X(r"dashed\(\[\[x/n,y/n\],\[X,Y\]\],px\(3\.4\),INK\.black,\.5,px\(7\),px\(6\)\);","");R("disc(X,Y,r*1.25,INK.black);disc(X,Y,r,g.ink);disc(X,Y,r*.42,INK.black);","disc(X,Y,r*1.15,g.ink);disc(X,Y,r*.42,INK.light);")
    X(r"if\(on\)ribbon\(S,px\(7\),INK\.light,\.75\);ribbons\(\);dashed\(S,px\(on\?[\d.]+:([\d.]+)\)",r"dashed(S,px(on?4:\1)")
    X(r"disc\(A\[0\],A\[1\],r,c\);disc\(A\[0\],A\[1\],r\*\.66,INK\.light\);disc\(A\[0\],A\[1\],r\*\.32,INK\.black\);","disc(A[0],A[1],r,c);disc(A[0],A[1],r*.30,INK.light);")
    X(r"shape\(B\[0\],B\[1\],\.707,\.707,r\*\.4,r\*\.4,1,r\*\.05,INK\.light\);","")
    # monsters: the water that lifts the map stays inside the paint
    R("ribbon(P,w*1.05,WET,.9)","ribbon(P,w*.90,WET,.95)");R("fin(1.03,WET,0,.93)","fin(.95,WET,0,.95)");R("*(f>1?1.035:1)","*f")
    R("B*1.42,B*1.10,5.2,0,WET,.96","B*1.35,B*1.035,5.2,0,WET,.96");R("ribbon(P,B*.21,WET,.9)","ribbon(P,B*.16,WET,.9)")
    R("ribbon(P,B*.42,WET,.7);ribbon(P.slice(0,11),B*.64,WET,.7)","ribbon(P,B*.35,WET,.8);ribbon(P.slice(0,11),B*.53,WET,.8)")
    R("stamp(hx,hy,h,B*1.32*br,B*1.14,1,WET,.93,.1)","stamp(hx,hy,h,B*1.25*br,B*1.08,1,WET,.95,.1)")
    R("stamp(x,y,0,R*1.08,R*.5,1,WET,1.15,.1);stamp(x,y-R*.26,0,R*.52,R*.42,1,GLOW,1.2,.3)","stamp(x,y,.04,R*1.01,R*.455,1,WET,1.1,.1);stamp(x,y-R*.26,0,R*.46,R*.36,1,GLOW,1.1,.3)")
    R("stamp(D.x,D.y,.6,r*1.25,r*1.2,1,WET,1.3,.2)","stamp(D.x,D.y,.6,r*1.18,r*1.13,1,WET,1.1,.2)")
    R("R*z,R*z,1,WET,a*w,sd+g*.23)","R*z*.95,R*z*.95,1,WET,a*w,sd+g*.23)")
    R("stamp(x,y,g,B*.31,B*.29,1,GLOW,1.4,.2+g*.1)","stamp(x,y,g,B*.26,B*.24,1,GLOW,1.2,.2+g*.1)")
    # a meteor's mark fills up as it falls
    i=s.index("seedL=sd;ribbon(ringOf(m.x,m.y,R,44)");j=s.index("mark();seedL=q0;",i)+len("mark();seedL=q0;")
    s=s[:i]+"stamp(m.x,m.y,sd*6,Math.max(.3,R*f*1.05),Math.max(.3,R*f*1.05),1,m.t<2&&boil%4<2?[.96,.42,.26]:[.84,.22,.24],.85,sd+.4);stamps(1,1);"+s[j:]
    # burned and smashed ground: how old it is comes only from ground that really burned, so no bright line runs round it
    R("void main(){vec2 r=vec2(nz(w/38.)","float age(vec2 p){vec2 q=(p-vec2(${GX.toFixed(1)},${GY.toFixed(1)}))/${GS.toFixed(2)}-.5,f=fract(q);ivec2 i=ivec2(floor(q));vec4 v=vec4(S(0,0),S(1,0),S(0,1),S(1,1)),k=vec4((1.-f.x)*(1.-f.y),f.x*(1.-f.y),(1.-f.x)*f.y,f.x*f.y)*smoothstep(-2.5,-.5,v)+1e-5;return dot(v,k)/dot(k,vec4(1.));}\nvoid main(){vec2 r=vec2(nz(w/38.)")
    R("x=t+M*1.8+2.2;","x=t+M*1.8+2.2;t=age(w+r);")
    R("float x=t+3.+M*1.2,","float x=t+3.+M*1.2;t=age(w+r);float ")
    # a busy bridge is one colour all over, not edged in it
    i=s.index("if(evac)for(const e of crossings)if(!wet[e]){const jam=flow[e]>1.2");j=s.index("jam?.75:.6)}",i)+len("jam?.75:.6)}")
    if not ny:
        s=s[:i]+s[j:]
        R("function span(e){ribbon(eP[e],eh[e]*2,INK.deck,.80)}","const JAMC=[.86,.50,.47],OPENC=[.62,.80,.64];function span(e){const on=evac&&!wet[e];ribbon(eP[e],eh[e]*2,on&&flow[e]>1.2?JAMC:on&&cntP[e]+cntC[e]>2?OPENC:INK.deck,.84)}")
    else:
        s=s[:i]+s[j:];k=s.index("bake('decks'",i);k=s.index("});",k)+3
        s=s[:k]+"if(evac)for(const e of crossings)if(!wet[e]){const jam=flow[e]>1.2;if(jam||cntP[e]+cntC[e]>2)ribbon(eP[e],eh[e]*2,jam?INK.red:INK.open,jam?.50:.36)}ribbons();"+s[k:]
    # time left at a closed building: a wedge of red that empties, not a ring
    X(r"P\.push\(\[x\+r\*Math\.cos\(a\),y\+r\*Math\.sin\(a\)\]\)\}ribbon\(P,w,soon","P.push([x+r*.5*Math.cos(a),y+r*.5*Math.sin(a)])}ribbon(P,r*.96,soon")
    X(r"(ribbon\(P,r\*\.96,soon&&boil%6<3\?INK\.gate:INK\.red)\)",r"\1,.34)")
    # buttons and labels
    R("</style>","#ui button,#ui #time,#clocks span,#help>div,#result>div,#mode,#track,#ini,#ui #shelter i,#ui #legend button,#ui #evacuate,#ui #mood,#beat,#scores{border-color:transparent!important}#ui #result button:not(#share),#ui #help button{background:#E2D5BA}#ui #enter button{background:#17110F!important}</style>")
    open(F,'w').write(s)
print('no outlines')
