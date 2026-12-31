# real paper and real brushes. One sheet of paper per game; long strokes for lines and vehicles, grit for buildings, broad washes for water. Runs last.
import re
LOAD=r'''/* a fresh sheet of paper every game, never the same one twice running */
const SHEETS=['cold','grain','rag','soft','laid','smooth','ripple','weave','fleck','colourdeckle','warmdeckle'],SHEET=(()=>{const q=new URLSearchParams(location.search).get('paper');if(SHEETS.includes(q))return q;let l='';try{l=localStorage.getItem('evac-paper')||''}catch(e){}const P=SHEETS.filter(k=>k!==l),k=P[Math.random()*P.length|0];try{localStorage.setItem('evac-paper',k)}catch(e){}return k})();
let sheetOn=0;{const tex=(unit,px4)=>{const t=gl.createTexture();gl.activeTexture(gl.TEXTURE0+unit);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(px4));gl.activeTexture(gl.TEXTURE0);return t},load=(t,unit,src)=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>{try{gl.activeTexture(gl.TEXTURE0+unit);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,i);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);ok()}catch(e){no(e)}gl.activeTexture(gl.TEXTURE0);dirty=true};i.onerror=no;i.src='%ART%'+src+'.jpg?v=1'});
const b=tex(5,[128,128,128,255]),c=tex(6,[200,200,200,255]),d=tex(7,[128,128,128,255]);load(b,5,'brushes').catch(()=>{});Promise.all([load(c,6,SHEET),load(d,7,SHEET+'-push')]).then(()=>{sheetOn=1;dirty=true}).catch(()=>{})}
'''
def studio(f,ny):
    s=open(f).read();assert 'SHEETS' not in s
    def R(a,b,n=1):
        nonlocal s;assert s.count(a)==n,(f,s.count(a),a[:110]);s=s.replace(a,b)
    R("const pPaper=prog(",LOAD.replace('%ART%','art/' if not ny else '../island/art/')+"const pPaper=prog(")
    # ---- paper: the photo itself lies over the finished picture, bumps, flecks and all
    R("uniform sampler2D F,S;","uniform sampler2D F,S,sheet,shove;uniform float has;vec2 two(sampler2D t,vec2 a,vec2 b){return mix(texture(t,a).rg,texture(t,b).rg,mixk)*2.-1.;}".replace("uniform float has;vec2 two","uniform float has,mixk;vec2 two"))
    R("uniform float amt,push,lit,k0,mixk,blur,dp;","uniform float amt,push,lit,k0,blur,dp;")
    R("p/=sqrt(mixk*mixk+(1.-mixk)*(1.-mixk));","float even=sqrt(mixk*mixk+(1.-mixk)*(1.-mixk));vec2 ua=w*k0/620.,ub=w*k0/310.+.37;p/=even;if(has>.5)p.ba=two(shove,ua,ub)/even;")
    R("c*=1.+lit*(1.-.75*t)*L;","if(has>.5){vec3 a=texture(sheet,ua).rgb,b=texture(sheet,ub).rgb,g=mix(a,b,mixk)*1.275;c*=mix(vec3(1.),max(1.+(g-1.)*1.5/even,vec3(.12)),1.-.7*t);}else c*=1.+lit*(1.-.75*t)*L;")
    R("gl.uniform1i(u.F,3);gl.uniform1i(u.S,4);","gl.uniform1i(u.F,3);gl.uniform1i(u.S,4);gl.uniform1i(u.sheet,6);gl.uniform1i(u.shove,7);gl.uniform1f(u.has,sheetOn);")
    # ---- brushes
    R("vec4 nz(vec2 p){","uniform sampler2D brushes;vec3 dab(vec2 p){return texture(brushes,p).rgb*2.-1.;}\nvec4 nz(vec2 p){")
    R("if(u.kz)","if(u.brushes)gl.uniform1i(u.brushes,5);if(u.kz)")
    i=s.index("return PAPER*pow(clamp(c/PAPER");j=s.index("}",i)
    s=s[:i]+"return PAPER*pow(clamp(c/PAPER,.02,1.),vec3(1.+clamp(c.g*1.7-.4,.1,1.)*(.26*dab(w/74.).b+.09*dab(r/31.+.37).b)));}\n/* buildings: the gritty brush, dabbed on */\nvec3 grit(vec3 c,vec2 w){return PAPER*pow(clamp(c/PAPER,.02,1.),vec3(1.+.56*dab(w/25.).g+.20*dab(w.yx/9.+.4).g));"+s[j:]
    R("c=wash(c,w*1.7+B.x*37.,h)","c=grit(c,w+B.x*37.)")
    # long strokes run along the line, fixed to the track, not to the train passing over it
    R("rb[rn++]=L;rb[rn++]=0;rb[rn++]=0;","rb[rn++]=L;rb[rn++]=from;rb[rn++]=0;");R("function rv(","let from=0;function rv(")
    R("out vec4 A;void main(){w=a.xy;A=vec4(a.zw,b.xy);","out vec4 A;out float Q;void main(){w=a.xy;Q=b.z+a.w;A=vec4(a.zw,b.xy);");R("flat in vec4 C;in vec4 A;","flat in vec4 C;in vec4 A;in float Q;")
    st="dab(vec2(Q/34.+C.r*3.7,A.x/A.z*.085+C.g*5.3+C.b*2.1)).r"
    R("O=vec4(mix(vec3(1.),C.rgb,k),1.);return;}O=vec4(c,k);","O=vec4(mix(vec3(1.),pow(max(C.rgb,.02),vec3(1.+.50*%s)),k),1.);return;}if(C.a<.99)c*=1.-.16*%s;O=vec4(c,k);"%(st,st))
    R("O=vec4(mix(vec3(1.),C.rgb,k),1.);return;","O=vec4(mix(vec3(1.),pow(max(C.rgb,.02),vec3(1.+(H.z<.5?0.:.50)*dab(vec2(p.x/30.+C.r*3.1+H.x,p.y/h.y*.10+C.g*5.3+C.b*2.)).r)),k),1.);return;")
    n=s.count("P.push([o.x,o.y])");assert n>=1;s=s.replace("P.push([o.x,o.y])","{if(!P.length)P.q=q;P.push([o.x,o.y])}")
    s,n=re.subn(r"ribbon\(P,Z\.line\*\(live\?1:\.62\)\*\(l\.thin\|\|1\),l\.mk,live\?1:\.7\)",r"(from=P.q,ribbon(P,Z.line*(live?1:.62)*(l.thin||1),l.mk,live?1:.7),from=0)",s);assert n>=1
    R("window.G={","window.G={SHEET,get sheetOn(){return sheetOn},")
    open(f,'w').write(s);print('studio',f)
if __name__=='__main__':
    studio('/home/claude/elasticlines/island/index.html',False);studio('/home/claude/nyc2/out/index.html',True)
