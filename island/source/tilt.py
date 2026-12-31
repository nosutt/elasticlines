# lean the page back as you go in. A true camera tilt, with the point under the fingers pinned. Runs last, on both games.
import re
def tilt(f,ny):
    s=open(f).read();assert 'pinned' not in s
    def R(a,b,n=1):
        nonlocal s;assert s.count(a)==n,(f,s.count(a),a[:110]);s=s.replace(a,b)
    # ---- the lens: leanK leans the far edge away, leanC shortens what leans
    R("uniform vec4 cam;vec4 P(vec2 w){return vec4((w-cam.xy)*cam.zw,0.,1.);}","uniform vec4 cam;uniform vec2 tl;vec4 P(vec2 w){vec2 q=(w-cam.xy)*cam.zw;return vec4(q.x,q.y*tl.y,0.,1.+tl.x*q.y);}\n/* the whole screen, and the piece of the map behind each corner of it */\nvec4 whole(vec2 a,vec2 h,out vec2 w){float y=-a.y,v=y/(tl.y-tl.x*y),D=1.+tl.x*v;w=cam.xy+vec2(a.x*D,-v)*h;return vec4(a.x*D,y*D,0.,D);}")
    n=s.count("w=cam.xy+a*half_;gl_Position=vec4(a.x,-a.y,0.,1.);");assert n==2,n
    s=s.replace("w=cam.xy+a*half_;gl_Position=vec4(a.x,-a.y,0.,1.);","gl_Position=whole(a,half_,w);")
    R("out vec2 w,v;void main(){v=vec2(a.x,-a.y);w=cam.xy+a*half_;gl_Position=vec4(v,0.,1.);}","out vec2 w;void main(){gl_Position=whole(a,half_,w);}")
    R("`in vec2 w,v;uniform sampler2D F,S;","`in vec2 w;uniform sampler2D F,S;");R("void main(){\nvec4 p=mix(texture(S","void main(){vec2 v=gl_FragCoord.xy/vec2(textureSize(F,0))*2.-1.;\nvec4 p=mix(texture(S")
    R("float ink(float d){return smoothstep(-px*.8,px*.8,d);}","float ink(float d){float e=px*.8/gl_FragCoord.w;return smoothstep(-e,e,d);}")
    R("if(u.boil)gl.uniform1f(u.boil,boil);","if(u.tl)gl.uniform2f(u.tl,leanK,leanC);if(u.boil)gl.uniform1f(u.boil,boil);")
    R("view=[cam.x-hw,cam.y-hh,cam.x+hw,cam.y+hh];","{const v=1/(leanC-leanK),D=1+leanK*v;view=[cam.x-hw*D,cam.y-hh*v,cam.x+hw*D,cam.y+hh/(leanC+leanK)]}")
    # ---- from screen to map and back
    R("function setCam(){","""let leanK=0,leanC=1;function lean(){const t=clamp((cam.z-1.25)/2.6,0,1),e=t*t*(3-2*t);leanK=LEAN*.27*e;leanC=1-LEAN*.30*e}const LEAN=1;
/* how far a spot on the screen is from the middle of the view, on the map */
const reach=(x,y)=>{const nx=x/cv.width*2-1,ny=1-y/cv.height*2,v=ny/(leanC-leanK*ny);return[nx*(1+leanK*v)*cv.width/2/scale,-v*cv.height/2/scale]};
const seen=(x,y)=>{const v=-(y-cam.y)*scale*2/cv.height,D=1+leanK*v;return[cv.width/2*(1+(x-cam.x)*scale*2/cv.width/D),cv.height/2*(1-v*leanC/D)]};
/* zoom and slide with one spot of the map pinned under one spot of the screen */
function pin(W0,x,y,z){cam.z=z;setCam();const o=reach(x,y);cam.x=W0[0]-o[0];cam.y=W0[1]-o[1];setCam()}
const under0=(x,y)=>{const o=reach(x,y);return[cam.x+o[0],cam.y+o[1]]};
function setCam(){lean();const far=36*clamp((cam.z-1)/1.2,0,1);""")
    if ny:
        R("cam.x=clamp(cam.x,8,92);cam.y=clamp(cam.y,Math.min(CY,-40+hh),Math.max(CY,BOT+62-hh))","cam.x=clamp(cam.x,8-far,92+far);cam.y=clamp(cam.y,Math.min(CY,-40+hh)-far,Math.max(CY,BOT+62-hh)+far)")
    else:
        R("cam.x=clamp(cam.x,0,104);cam.y=clamp(cam.y,Math.min(CY0,hh-40),Math.max(CY0,H-hh+45))","cam.x=clamp(cam.x,-far,104+far);cam.y=clamp(cam.y,Math.min(CY0,hh-40)-far,Math.max(CY0,H-hh+45)+far)")
    R("return[cam.x+(x-cv.width/2)/scale,cam.y+(y-cv.height/2)/scale]};","return under0(x,y)};")
    R("cx:cam.x,cy:cam.y,z:cam.z,s:scale}}","z:cam.z};gest.W=under0(gest.x,gest.y)}")
    R("s1=g.s/g.z*z;cam.z=z;cam.x=g.cx+(g.x-cv.width/2)/g.s-(x-cv.width/2)/s1;cam.y=g.cy+(g.y-cv.height/2)/g.s-(y-cv.height/2)/s1;setCam();zoomed();","_=pin(g.W,x,y,z);zoomed();")
    R("const[X,Y]=XY(e),x=X-cv.width/2,y=Y-cv.height/2,s0=scale,z0=cam.z;cam.z=clamp(cam.z*Math.exp(-e.deltaY*.002),1,9);const s1=s0/z0*cam.z;cam.x+=x/s0-x/s1;cam.y+=y/s0-y/s1;setCam();","const[X,Y]=XY(e);pin(under0(X,Y),X,Y,clamp(cam.z*Math.exp(-e.deltaY*.002),1,9));")
    R("const q=XY(e);cam.x-=(q[0]-pan[0])/scale;cam.y-=(q[1]-pan[1])/scale;pan=q;setCam();","const q=XY(e);pin(under0(...pan),q[0],q[1],cam.z);pan=q;")
    # ---- the little clocks follow
    m=re.search(r"e\.style\.transform=`translate\(\$\{\(sheetX\+cv\.clientWidth/2\+\(b\.c\[0\]-cam\.x\)\*cssu\)\.toFixed\(1\)\}px,\$\{\(cv\.clientHeight/2\+\(b\.c\[1\]-cam\.y\+(.*?)\)\*cssu\+5\)\.toFixed\(1\)\}px\)",s);assert m
    s=s.replace(m.group(0),"const at2=seen(b.c[0],b.c[1]+%s);e.style.transform=`translate(${(sheetX+at2[0]/dpr()).toFixed(1)}px,${(at2[1]/dpr()+5).toFixed(1)}px)"%m.group(1))
    R("window.G={","window.G={seen,under0,pin,get leanK(){return leanK},")
    open(f,'w').write(s);print('tilt',f)
if __name__=='__main__':
    tilt('/home/claude/elasticlines/island/index.html',False);tilt('/home/claude/nyc2/out/index.html',True)
