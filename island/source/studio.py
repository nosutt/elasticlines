# real paper and real brushes. One sheet of paper per game; long strokes for lines and vehicles, grit for buildings, broad washes for water. Runs last.
import re
LOAD=r'''/* a fresh sheet of paper every game, never the same one twice running */
const SHEETS=['cold','grain','rag','soft','laid','smooth','fleck','colourdeckle','warmdeckle'],SHEET=(()=>{const q=new URLSearchParams(location.search).get('paper');if(SHEETS.includes(q))return q;let l='';try{l=localStorage.getItem('evac-paper')||''}catch(e){}const P=SHEETS.filter(k=>k!==l&&k!=='colourdeckle'&&k!=='warmdeckle'),u=Math.random(),k=u<.46?'colourdeckle':u<.62?'warmdeckle':P[Math.random()*P.length|0];try{localStorage.setItem('evac-paper',k)}catch(e){}return k})();
let sheetOn=0;{const tex=(unit,px4)=>{const t=gl.createTexture();gl.activeTexture(gl.TEXTURE0+unit);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(px4));gl.activeTexture(gl.TEXTURE0);return t},load=(t,unit,src)=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>{try{gl.activeTexture(gl.TEXTURE0+unit);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,i);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);ok()}catch(e){no(e)}gl.activeTexture(gl.TEXTURE0);dirty=true};i.onerror=no;i.src='%ART%'+src+'.jpg?v=1'});
const b=tex(5,[128,128,128,255]),c=tex(6,[200,200,200,255]),d=tex(7,[128,128,128,255]);load(b,5,'brushes').catch(()=>{});Promise.all([load(c,6,SHEET),load(d,7,SHEET+'-push')]).then(()=>{sheetOn=1;dirty=true}).catch(()=>{})}
'''
POOL=r"""/* paint runs to the edges and dries there. For that each spot has to know how far it is from the edge of its block, or from the shore */
const PB=[XL-%M%,LO-%M%,XH-XL+2*%M%,HI-LO+2*%M%],DEEP=[%DB%,%DW%];let poolT=null,pooled=0;
function edt(M,w,h){const I=1e9,D=new Float32Array(w*h),n=Math.max(w,h),f=new Float32Array(n),v=new Int32Array(n),z=new Float32Array(n+1);for(let i=0;i<D.length;i++)D[i]=M[i]?I:0;const run=(o,st,m)=>{for(let i=0;i<m;i++)f[i]=D[o+i*st];let k=0;v[0]=0;z[0]=-I;z[1]=I;for(let q=1;q<m;q++){let s;for(;;){const p=v[k];s=(f[q]+q*q-f[p]-p*p)/(2*q-2*p);if(s<=z[k]&&k>0)k--;else break}if(s<=z[k]){v[k]=q}else{k++;v[k]=q}z[k]=k?s:-I;z[k+1]=I}k=0;for(let q=0;q<m;q++){while(z[k+1]<q)k++;const p=v[k];D[o+q*st]=(q-p)*(q-p)+f[p]}};for(let x=0;x<w;x++)run(x,w,h);for(let y=0;y<h;y++)run(y*w,1,w);for(let i=0;i<D.length;i++)D[i]=Math.sqrt(D[i]);return D}
function pools(){pooled=1;const R=%RES%,w=Math.round(PB[2]*R),h=Math.round(PB[3]*R),t=gl.createTexture(),fb=gl.createFramebuffer();gl.activeTexture(gl.TEXTURE8);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null);gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);gl.activeTexture(gl.TEXTURE9);gl.bindTexture(gl.TEXTURE_2D,null);gl.viewport(0,0,w,h);gl.disable(gl.BLEND);
 const shot=(P,go)=>{gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);const u=use(P);gl.uniform4f(u.cam,PB[0]+PB[2]/2,PB[1]+PB[3]/2,2/PB[2],-2/PB[3]);gl.uniform2f(u.tl,0,1);if(u.pools)gl.uniform1i(u.pools,5);go(u);const o=new Uint8Array(w*h*4),m=new Uint8Array(w*h);gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,o);for(let i=0;i<m.length;i++)m[i]=o[i*4+3]>127?1:0;return m};
 const B=edt(shot(pBlock,u=>{%BLK%}),w,h),L=shot(pLand,()=>{gl.bindVertexArray(vLand);gl.drawArrays(gl.TRIANGLES,0,lv.length/2)});for(let i=0;i<L.length;i++)L[i]=1-L[i];const S=edt(L,w,h),o=new Uint8Array(w*h*4);for(let i=0;i<w*h;i++){o[i*4]=Math.min(255,B[i]/R/DEEP[0]*255);o[i*4+1]=Math.min(255,S[i]/R/DEEP[1]*255);o[i*4+3]=255}
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.deleteFramebuffer(fb);gl.deleteTexture(t);const q=gl.createTexture();gl.activeTexture(gl.TEXTURE8);gl.bindTexture(gl.TEXTURE_2D,q);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,o);for(const k of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.LINEAR);for(const k of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);poolT=q;gl.activeTexture(gl.TEXTURE0);gl.viewport(0,0,cv.width,cv.height);gl.enable(gl.BLEND);OVER()}
"""
def studio(f,ny):
    s=open(f).read();assert 'SHEETS' not in s
    def R(a,b,n=1):
        nonlocal s;assert s.count(a)==n,(f,s.count(a),a[:110]);s=s.replace(a,b)
    R("const pPaper=prog(",LOAD.replace('%ART%','art/' if not ny else '../island/art/')+"const pPaper=prog(")
    P=POOL
    for a,b in(('%M%','62' if not ny else '26'),('%DB%','5' if not ny else '1.7'),('%DW%','15' if not ny else '10'),('%RES%','4' if not ny else '6'),('%BLK%','gl.bindVertexArray(vBlk);gl.drawArrays(gl.TRIANGLES,0,bv.length/2)' if not ny else 'gl.uniform1i(u.S,1);gl.bindVertexArray(vBlk);gl.drawElements(gl.TRIANGLES,mT[1],gl.UNSIGNED_INT,0)')):P=P.replace(a,b)
    R("\nfunction draw(){","\n"+P+"function draw(){if(!pooled){const t0=performance.now();pools();window.POOLMS=performance.now()-t0}")
    # ---- paper: the photo itself lies over the finished picture, bumps, flecks and all
    R("uniform sampler2D F,S;","uniform sampler2D F,S,sheet,shove;uniform float has;vec2 two(sampler2D t,vec2 a,vec2 b){return mix(texture(t,a).rg,texture(t,b).rg,mixk)*2.-1.;}".replace("uniform float has;vec2 two","uniform float has,mixk;vec2 two"))
    R("uniform float amt,push,lit,k0,mixk,blur,dp;","uniform float amt,push,lit,k0,blur,dp;")
    R("p/=sqrt(mixk*mixk+(1.-mixk)*(1.-mixk));","float even=sqrt(mixk*mixk+(1.-mixk)*(1.-mixk));vec2 ua=w*k0/620.,ub=w*k0/310.+.37;p/=even;if(has>.5)p.ba=two(shove,ua,ub)/even;")
    R("c*=1.+lit*(1.-.75*t)*L;","if(has>.5){vec3 a=texture(sheet,ua).rgb,b=texture(sheet,ub).rgb,g=mix(a,b,mixk)*1.275;c*=mix(vec3(1.),max(1.+(g-1.)*1.5/even,vec3(.12)),1.-.7*t);}else c*=1.+lit*(1.-.75*t)*L;")
    R("gl.uniform1i(u.F,3);gl.uniform1i(u.S,4);","gl.uniform1i(u.F,3);gl.uniform1i(u.S,4);gl.uniform1i(u.sheet,6);gl.uniform1i(u.shove,7);gl.uniform1f(u.has,sheetOn);")
    # ---- brushes
    R("vec4 nz(vec2 p){","uniform sampler2D brushes,pools;uniform vec4 pbox;uniform vec2 deep;vec2 pool(vec2 w){return texture(pools,vec2((w.x-pbox.x)/pbox.z,1.-(w.y-pbox.y)/pbox.w)).rg*deep;}\nvec3 dab(vec2 p){return texture(brushes,p).rgb*2.-1.;}\nvec4 nz(vec2 p){")
    R("if(u.kz)","if(u.brushes)gl.uniform1i(u.brushes,5);if(u.pools){gl.uniform1i(u.pools,8);gl.uniform4f(u.pbox,...PB);gl.uniform2f(u.deep,...DEEP)}if(u.kz)")
    i=s.index("return PAPER*pow(clamp(c/PAPER");j=s.index("}",i)
    s=s[:i]+"""return PAPER*pow(clamp(c/PAPER,.02,1.),vec3(1.+clamp(c.g*1.7-.4,.1,1.)*(.26*dab(w/74.).b+.09*dab(r/31.+.37).b)));}\n/* one block, one load of paint: pale where the brush was dry, running to the edges, heaviest on the side it ran to */\nvec3 grit(vec3 c,vec2 w,float seed){vec2 u=w+seed*37.;float D=deep.x,d=pool(w).x,e0=D*.06;vec2 g=vec2(pool(w+vec2(e0,0.)).x-pool(w-vec2(e0,0.)).x,pool(w+vec2(0.,e0)).x-pool(w-vec2(0.,e0)).x);float n=dab(u/25.).g,m=dab(u/(D*9.)).b,r=fract(seed*91.7),q=fract(seed*47.3),an=seed*43.;
float side=dot(-g,vec2(cos(an),sin(an)))/(e0*2.),L=D*(.16+.14*q);d=max(d+D*(.10*n+.13*m),0.);float e=exp(-d/L)*(1.05+.75*side),rim=exp(-d/(D*.035))*.30;
return PAPER*pow(clamp(c/PAPER,.02,1.),vec3(max(.24+.36*r+e*(.85+.5*fract(seed*29.1))+rim+.40*n*(.45+.55*r)+.16*m,.12)));}\n/* water: deeper along the banks, washed out in the middle, no two stretches alike */\nvec3 water(vec3 c,vec2 w){float f=clamp(c.g*1.7-.4,.12,1.),D=deep.y,n=dab(w/74.).b,m=dab(w/(D*2.2)+.21).b,k=dab(w/190.+.6).b;float d=max(pool(w).y+D*(.10*n+.10*m),0.);float e=exp(-d/(D*(.17+.05*k)));return PAPER*pow(clamp(c/PAPER,.02,1.),vec3(1.+f*(-.36+1.05*e+.30*k+.24*n+.13*m)));"""+s[j:]
    R("c=wash(c,w*1.7+B.x*37.,h)","c=grit(c,w,B.x)");R("c=wash(c,w,h);","c=water(c,w);")
    # long strokes run along the line, fixed to the track, not to the train passing over it
    R("rb[rn++]=L;rb[rn++]=0;rb[rn++]=0;","rb[rn++]=L;rb[rn++]=from;rb[rn++]=0;");R("function rv(","let from=0;function rv(")
    R("out vec4 A;void main(){w=a.xy;A=vec4(a.zw,b.xy);","out vec4 A;out float Q;void main(){w=a.xy;Q=b.z+a.w;A=vec4(a.zw,b.xy);");R("flat in vec4 C;in vec4 A;","flat in vec4 C;in vec4 A;in float Q;")
    LN="float zz=fract(QQ*17.31),z2=fract(QQ*43.77),ac=A.x/A.z,drift=dab(vec2(Q/120.+QQ,.3+QQ)).b;float tt=1.+.42*(zz-.5)+dab(vec2(Q/(20.+34.*z2)+QQ*7.,ac*(.04+.13*zz)+QQ*5.7+.22*drift)).r*(.10+.46*z2)+.30*dab(vec2(Q/46.+QQ*3.,ac*.05+QQ)).b+.24*(exp(-(1.-abs(ac))/.28)-.32);"
    R("O=vec4(mix(vec3(1.),C.rgb,k),1.);return;}O=vec4(c,k);",LN+"O=vec4(mix(vec3(1.),pow(max(C.rgb,.02),vec3(max(tt,.45))),k),1.);return;}if(C.a<.99)c*=1.-.12*dab(w/38.).b-.10*dab(vec2(Q/40.,A.x/A.z*.09)).r;O=vec4(c,k);")
    R("in float Q;","in float Q;flat in float QQ;");R("out float Q;void main(){w=a.xy;","out float Q;flat out float QQ;void main(){w=a.xy;QQ=b.w;")
    # vehicles: every one painted separately. Its number rides along in the shape's kind
    R("O=vec4(mix(vec3(1.),C.rgb,k),1.);return;","{float s=fract(H.z)*2.4,a=fract(s*17.31+.1),b=fract(s*43.77+.3),e=fract(s*91.13+.7),mh=min(h.x,h.y),tt=1.;if(H.z>.5)tt=1.+.40*(e-.5)+dab(vec2(p.x/(12.+30.*a)+s*9.,p.y/h.y*(.03+.15*b)+e*7.)).r*(.05+.62*b*b)+(exp(-max(d,0.)/(mh*(.22+.25*a)))-.42)*(.10+.62*a)+p.x/h.x*(e-.5)*.75+p.y/h.y*(b-.5)*.5+dab(p/11.+s*5.).g*.34*a;O=vec4(mix(vec3(1.),pow(max(C.rgb,.02),vec3(max(tt,.36))),k),1.);return;}")
    R("Z.tL/2,Z.tW/2,1,Z.tW*.2,","Z.tL/2,Z.tW/2,1+.4*((trains.indexOf(t)*.618+k*.2718+.11)%1),Z.tW*.2,")
    s,n=re.subn(r"(Z\.carW\*\(c\.bus\?1\.2:1\)/2),1,",r"\1,1+.4*((c.tone*13.7)%1),",s);assert n==1
    R("if(v.kind==='boat'){shape(x,y,ux,uy,L,L*.46,2,0,","const sd=.4*((craft.indexOf(v)*.618+.23)%1);if(v.kind==='boat'){shape(x,y,ux,uy,L,L*.46,2+sd,0,")
    R("L*.86,L*.44,0,0,tk('heli')","L*.86,L*.44,4+sd,0,tk('heli')");R("L*.5,L*.14,3,0,tk('heli')","L*.5,L*.14,3+sd,0,tk('heli')")
    R("if(H.z<.5)d=min(h.x,h.y)*(1.-length(p/h));","if(H.z<.5||H.z>3.9)d=min(h.x,h.y)*(1.-length(p/h));")
    # split each line where the brush was lifted. The two ends lie over each other, which is the dark spot
    i=s.index("const run=(a,b)=>{if(b-a<Z.line*.3)return;if(live){");j=s.index("}}}",s.index("for(const j0 of l.J)",i))+3
    s=s[:i]+"if(!l.J){l.J=[];let j=5+3*((l.i*.37)%1);while(j<l.len){l.J.push(j);j+=9+13*((j*.618+l.i*.41)%1)}}const run=(a,b)=>{let i=0,x=a;const f=back*3.1;while(i<l.J.length&&l.J[i]+f<=a+Z.line)i++;for(;i<l.J.length&&l.J[i]+f<b-Z.line;i++){lay1(x,l.J[i]+f,i);x=l.J[i]+f}lay1(x,b,i)},lay1=(a,b,no)=>{if(b-a<Z.line*.3)return;seedL=(no*.618+l.i*.377+back*.19+.07)%1;"+s[j:]
    R("rb[rn++]=from;rb[rn++]=0;","rb[rn++]=from;rb[rn++]=seedL;");R("let from=0;function rv(","let from=0,seedL=0;function rv(")
    n=s.count("P.push([o.x,o.y])");assert n>=1;s=s.replace("P.push([o.x,o.y])","{if(!P.length)P.q=q;P.push([o.x,o.y])}")
    s,n=re.subn(r"ribbon\(P,Z\.line\*\(live\?1:\.62\)\*\(l\.thin\|\|1\),l\.mk,live\?1:\.7\)",r"(from=P.q,ribbon(P,Z.line*(live?1:.62)*(l.thin||1),l.mk,live?1:.7),from=0)",s);assert n>=1
    R("window.G={","window.G={SHEET,get sheetOn(){return sheetOn},")
    open(f,'w').write(s);print('studio',f)
if __name__=='__main__':
    studio('/home/claude/elasticlines/island/index.html',False);studio('/home/claude/nyc2/out/index.html',True)
