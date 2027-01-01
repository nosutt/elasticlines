# how the game opens: a painted globe turns to the place, a dot lands, a square lights up, and we dive until it is the map you play on. Real coastlines all the way. Runs after day.py
import json
CITY=json.load(open('/home/claude/isl/city_globe.json'))
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(F,a[:90],s.count(a));s=s.replace(a,b)
JS=r'''/* ---------- the opening: from the whole world down to this one place ---------- */
const GLOBE=(()=>{const BASE='%BASE%';const G=LEVEL.globe,key='evac-globe-'+(typeof DAY!=='undefined'&&DAY?TODAY:LID),no={on:false,full:false,paint(){},begin(){$('load').remove()}};let seen1=!!window.PINNED;if(!window.DEALT)try{seen1=sessionStorage.getItem(key)==='1'}catch(e){}if(!G||seen1&&!/[?&]globe/.test(location.search))return no;
 const P=prog(`in vec2 a;uniform vec2 half_;out vec2 w;void main(){gl_Position=whole(a,half_,w);}`,`in vec2 w;uniform sampler2D W,Z,C,T;uniform vec4 nm;uniform vec4 A,wide,sq;uniform vec2 o,mid;uniform vec3 E0,N0,P0,E1,N1,P1;uniform float far,al,dot_,s1;const float R=6371.;
float join(float d,vec2 t,float w,float L){float top=32.*L/512.,s=smoothstep(.60,.95,abs(t.x)/top);return mix(d,d*t.x>0.?mix(t.x,sign(t.x)*max(abs(t.x),abs(d)),s):t.x,w);}
vec2 tile(vec2 l,float L,vec2 at){vec2 u=vec2(l.x,-l.y)/L+.5;float e=max(abs(u.x-.5),abs(u.y-.5));return vec2((texture(Z,(clamp(u,.003,.997)+at)*.5).r-.5)*63.75*L/512.,1.-smoothstep(.40,.495,e));}
void main(){vec2 q=w*kz,km=mat2(A.x,A.z,A.y,A.w)*(w-o);vec2 X=vec2(km.x,-km.y)/R;float n1=nz(w/26.).g,n2=nz(w/9.).r,n3=dab(w/31.).b;float rr=length(X),rim=(1.-rr)*R/s1+n1*.55+n2*.30;vec3 bg=PAPER*pow(vec3(1.02,1.0,.985),vec3(1.+.8*n3+.5*n1));
vec3 c;if(rim<-1.2){c=bg;}else{float z=sqrt(max(1.-min(rr*rr,1.),0.));vec3 p=normalize(X.x*E0+X.y*N0+z*P0);float lo=atan(p.y,p.x),la=asin(clamp(p.z,-1.,1.));vec2 g=vec2(lo/6.2831853+.5,.5-la/3.14159265);
float d=(textureLod(W,g,0.).r-.5)*63.75*19.5*max(.35,cos(la)*.5+.5);vec2 l=vec2(dot(p,E1),dot(p,N1))*R;if(dot(p,P1)>0.){vec2 t;float pk=s1*px;
t=tile(l,wide.w,vec2(1.,1.));d=join(d,t,t.y*smoothstep(.16,.5,wide.w/512./pk),wide.w);t=tile(l,wide.z,vec2(0.,1.));d=join(d,t,t.y*smoothstep(.16,.5,wide.z/512./pk),wide.z);t=tile(l,wide.y,vec2(1.,0.));d=join(d,t,t.y*smoothstep(.16,.5,wide.y/512./pk),wide.y);t=tile(l,wide.x,vec2(0.,0.));d=join(d,t,t.y*smoothstep(.16,.5,wide.x/512./pk),wide.x);}
d=d/s1+(n2*.16+nz(w/3.4).g*.10+n1*.14);float D=deep.y,n=dab(w/74.).b,m=dab(w/(D*2.2)+.21).b,k=dab(w/190.+.6).b,dd=max(-d*mix(1.,2.6,far)+D*(.10*n+.10*m),0.),e=exp(-dd/(D*(.17+.05*k)));vec3 c0=vec3(.675,.775,.715);float f=clamp(c0.g*1.7-.4,.12,1.);vec3 sea=PAPER*pow(clamp(c0/PAPER,.02,1.),vec3(1.+f*(-.36+1.05*e+.30*k+.24*n+.13*m)+far*.55));
/* the lands of a painted globe: green where it rains, ochre where it does not, ice at the ends. It washes out as we come down */
vec2 cl=textureLod(C,g,0.).rg;float dry=cl.r+.22*nz(p.xy*.31+p.z*.17).g+.14*nz(p.yz*.7).r,ice=smoothstep(.35,.65,cl.g+.12*nz(p.xy*.6).g);vec3 tint=mix(vec3(.66,.775,.56),vec3(.90,.76,.52),clamp(dry,0.,1.));tint=mix(tint,PAPER*1.05,ice);float wash=far*(.72+.35*n3+.20*n1);vec3 lnd=mix(PAPER,PAPER*pow(clamp(tint/PAPER,.05,1.1),vec3(1.05+.9*exp(-max(d,0.)/.55)+.35*n2)),clamp(wash,0.,1.));
c=mix(sea,lnd,smoothstep(-.10,.10,d));
/* round: paint gathers toward the edge, light from the upper left */
float li=dot(normalize(vec3(X*vec2(1.,1.),z)),normalize(vec3(-.45,.55,.75)));c=PAPER*pow(clamp(c/PAPER,.02,1.1),vec3(1.+far*(.95*pow(clamp(1.-li,0.,1.),1.6)+.85*exp(-max(rim,0.)/.8))));c=mix(bg,c,smoothstep(-.14,.14,rim));}
/* the square: light falls inside it, the rest dims a little */
vec2 v=w-mid;float b=max(abs(v.x+n1*.25),abs(v.y+n2*.22))-sq.x+dab(w/17.).r*.16,in_=smoothstep(.12,-.12,b);if(sq.y>0.){c=PAPER*pow(clamp(c/PAPER,.02,1.2),vec3(1.+.42*sq.y*(1.-in_)));c=mix(c,min(c*1.10+vec3(.10,.075,.015),vec3(1.)),in_*sq.y);float st=exp(-pow(b/(.30+.10*dab(w/11.).g),2.));c=mix(c,vec3(1.,.90,.52),clamp(st*(.85+.5*dab(w/7.).b),0.,1.)*sq.y*.95);c+=vec3(.16,.11,.02)*exp(-abs(b)/1.5)*sq.y*(1.-in_);}
if(dot_>0.){float r=length(v+vec2(n2,n1)*.10)-dot_+.14*dab(w/5.).r,i=smoothstep(.10,-.10,r);c=mix(c,PAPER*pow(vec3(.86,.13,.16),vec3(.82+.55*exp(r/.28)+.25*n3)),i*.95);}
/* the name of the place: the paper is washed pale, then lettered in ink */
if(nm.w>0.){vec2 t=(w-nm.xy+vec2(n2*.10+dab(w/6.).r*.07,n1*.08+dab(w/5.).g*.07))/vec2(nm.z,nm.z*.25)+.5;if(max(abs(t.x-.5),abs(t.y-.5))<.5){float halo=smoothstep(.0,.60,textureLod(T,t,5.6).r),k=smoothstep(.36,.62,textureLod(T,t,0.).r+.10*dab(w/3.).b);c=mix(c,PAPER*1.05,halo*.42*nm.w);c=mix(c,PAPER*pow(vec3(.10,.085,.08),vec3(.80+.30*n3+.25*dab(w/2.6).r)),k*nm.w);}}
O=vec4(c,al);}`,['a']);
 const tex=(unit,src)=>new Promise((ok,bad)=>{const t=gl.createTexture(),i=new Image();i.onload=()=>{gl.activeTexture(gl.TEXTURE0+unit);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,unit===14?gl.RGB8:gl.R8,unit===14?gl.RGB:gl.RED,gl.UNSIGNED_BYTE,i);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,unit!==13?gl.REPEAT:gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.activeTexture(gl.TEXTURE0);ok()};i.onerror=bad;i.src=src});
 const got=Promise.all([tex(12,BASE+'daily/world.webp?v=3'),tex(14,BASE+'daily/land.png?v=1'),tex(13,BASE+G.img+'?v=BUILDID')]).then(()=>true).catch(()=>false);
 /* lettering */
{const k=document.createElement('canvas');k.width=1024;k.height=256;const x=k.getContext('2d'),L=(LEVEL.title||[LEVEL.name]).slice(0,2);x.fillStyle='#000';x.fillRect(0,0,1024,256);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';const put=(t,y,z)=>{x.font=`bold ${z}px Georgia,'Times New Roman',serif`;const m=x.measureText(t).width;if(m>980)x.font=`bold ${z*980/m|0}px Georgia,'Times New Roman',serif`;x.fillText(t,512,y)};put(L[0],L[1]?84:128,104);if(L[1])put(L[1],186,70);const t=gl.createTexture();gl.activeTexture(gl.TEXTURE15);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,k);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.activeTexture(gl.TEXTURE0)}
 const rad=Math.PI/180,frame=(la,lo)=>{la*=rad;lo*=rad;const c=Math.cos;return[[-Math.sin(lo),c(lo),0],[-Math.sin(la)*c(lo),-Math.sin(la)*Math.sin(lo),c(la)],[c(la)*c(lo),c(la)*Math.sin(lo),Math.sin(la)]]},mixn=(a,b,t)=>a+(b-a)*t,ease=t=>t<.5?4*t*t*t:1-(-2*t+2)**3/2,out=t=>1-(1-t)**3,ramp=(t,a,b)=>clamp((t-a)/(b-a),0,1);
 const M=G.M,sf=Math.sqrt(Math.abs(M[0]*M[3]-M[1]*M[2])),N=M.map(v=>v/sf);
 /* ms: turning, the dot, the square, the dive, and the city painting itself in */
 const TT={turn:2100,dot:1750,sq:2500,go:4100,down:7850,end:8950};
 /* straight above for the dive. A map that opens close up leans in after we land */
 let aim=null,home0=null;const over=()=>{if(aim||cam.z<1.26)return;aim=[cam.x,cam.y,cam.z];home0=[(XL+XH)/2,(LO+HI)/2+4,1.06];[cam.x,cam.y,cam.z]=home0;setCam();home0=[cam.x,cam.y,cam.z]};
 const me={on:true,full:true,t:0,lean(now){if(!aim)return false;if(!me.l0)me.l0=now;const t=ramp(now-me.l0,0,1500),e=t*t*(3-2*t);cam.z=home0[2]*Math.pow(aim[2]/home0[2],e);setCam();const k=(1/home0[2]-1/cam.z)/(1/home0[2]-1/aim[2]);cam.x=mixn(home0[0],aim[0],k);cam.y=mixn(home0[1],aim[1],k);setCam();dirty=true;if(t>=1){aim=null;zoomed()}return true},stop(){aim=null},paint(){if(!me.on)return;const t=me.t,u=use(P),z=ease(ramp(t,TT.go,TT.down)),S0=6371/Math.min(40,cv.width/scale*.43),s=Math.exp(mixn(Math.log(S0),Math.log(sf),z)),tr=ramp(z,.55,1),A=[0,1,2,3].map(i=>mixn([1,0,0,1][i],N[i],tr*tr*(3-2*tr))*s),mid=[cam.x,cam.y],of=[mixn(mid[0],G.o[0],z),mixn(mid[1],G.o[1],z)],turn=out(ramp(t,0,TT.turn)),B=frame(G.lat+(1-turn)*(G.lat>0?-26:26),G.lon-(1-turn)*95),C=frame(G.lat,G.lon),dz=ramp(t,TT.dot,TT.dot+420),dd=dz<=0?0:(1.15+1.5*Math.exp(-dz*5)*Math.cos(dz*9))*(1-ramp(z,.35,.75)),sa=ramp(t,TT.sq,TT.sq+500),fl=sa<1&&sa>0?sa*(.75+.25*Math.sin(t*.045)):sa;
  gl.uniform2f(u.half_,cv.width/2/scale,cv.height/2/scale);gl.uniform4f(u.cam,cam.x+jx,cam.y+jy,1,1);gl.uniform2f(u.deep,...DEEP);gl.uniform1i(u.W,12);gl.uniform1i(u.Z,13);gl.uniform1i(u.C,14);gl.uniform1i(u.T,15);{const zz=Math.pow(S0/s,.92);gl.uniform4f(u.nm,of[0],of[1]+4.2*zz+10.5,66,ramp(t,TT.sq+150,TT.sq+750)*(1-ramp(z,.03,.12)))}gl.uniform4f(u.A,...A);gl.uniform4f(u.wide,...G.w);gl.uniform4f(u.sq,4.2*Math.pow(S0/s,.92),fl*(1-ramp(z,.16,.40)),0,0);gl.uniform2f(u.o,...of);gl.uniform2f(u.mid,...of);for(const[k,v]of[['E0',B[0]],['N0',B[1]],['P0',B[2]],['E1',C[0]],['N1',C[1]],['P1',C[2]]])gl.uniform3f(u[k],...v);gl.uniform1f(u.far,1-ramp(z,.18,.62));gl.uniform1f(u.al,1-ramp(t,TT.down-150,TT.end));gl.uniform1f(u.dot_,Math.max(0,dd));gl.uniform1f(u.s1,s);OVER();gl.bindVertexArray(vFull);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)},
  /* for pictures and tests */at(t){over();me.on=t<TT.end;me.t=t;me.full=t<TT.down-150;draw()},
  tick(now){if(!me.t0)me.t0=now;me.t=now-me.t0;if(me.t>=TT.end)return me.done();me.full=me.t<TT.down-150;if(!me.full){const f=ramp(me.t,TT.down,TT.end);$('ui').style.opacity=f;$('fly').style.opacity=f}draw()},
  done(){me.on=me.full=false;$('ui').style.opacity=$('fly').style.opacity='';$('ui').style.pointerEvents='';removeEventListener('pointerdown',me.skip,true);try{sessionStorage.setItem(key,'1')}catch(e){}dirty=true;draw()},
  skip(e){if(me.on&&me.ok){e.preventDefault();e.stopPropagation();const t=performance.now()-me.t0;if(t<TT.down-150)me.t0=performance.now()-(TT.down-150)}},
  begin(){over();$('ui').style.opacity=$('fly').style.opacity=0;$('ui').style.pointerEvents='none';addEventListener('pointerdown',me.skip,true);Promise.race([got,new Promise(r=>setTimeout(r,5000,false))]).then(ok=>{me.ok=ok;$('load').remove();if(!ok)me.done()})}};me.T=TT;return me})();
'''
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read();k=s.index('const LEVELS={')+len('const LEVELS=');j,n=json.JSONDecoder().raw_decode(s[k:])
    if ny:j['nyc']['globe']=CITY['nyc']
    else:j['manhattan']['globe']=CITY['manhattan'];j['manhattan']['title']=['Manhattan','New York'];j['sandyhook']['title']=['Sandy Hook','New Jersey'];j['sandyhook']['globe']=json.load(open('/home/claude/isl/hook_globe.json'))
    s=s[:k]+json.dumps(j,ensure_ascii=False).replace('</','<\\/')+s[k+n:]
    R("fillCity();sizes();for(const t of trains)placeTrain(t);resize();",JS.replace("%BASE%","../island/" if ny else "")+"fillCity();sizes();for(const t of trains)placeTrain(t);resize();")
    R("noodles(.1);addEventListener('resize',resize);draw();$('load').remove();","noodles(.1);addEventListener('resize',resize);if(!GLOBE.on)draw();")
    R("window.G={DIAL,","GLOBE.begin();\nwindow.G={GLOBE,DIAL,")
    R("requestAnimationFrame(function f(now){const real=","requestAnimationFrame(function f(now){if(GLOBE.on){last=now;if(GLOBE.ok)GLOBE.tick(now);requestAnimationFrame(f);return}if(GLOBE.lean&&!(touches.size))GLOBE.lean(now);else if(GLOBE.stop)GLOBE.stop();const real=")
    VIG="gl.blendFunc(gl.DST_COLOR,gl.ZERO);const u=use(pVig);gl.uniform1f(u.red,0);gl.uniform1f(u.storm,0);gl.bindVertexArray(vFull);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);OVER();return}"
    R("gl.enable(gl.BLEND);gl.disable(gl.DEPTH_TEST);OVER();\n  const storm=","gl.enable(gl.BLEND);gl.disable(gl.DEPTH_TEST);OVER();if(GLOBE.full){if(GLOBE.ok===false)return;GLOBE.paint();paper();"+VIG+"\n  const storm=")
    R("  paper();gl.blendFunc(gl.DST_COLOR,gl.ZERO);const u=use(pVig)","  GLOBE.paint();paper();gl.blendFunc(gl.DST_COLOR,gl.ZERO);const u=use(pVig)")
    open(F,'w').write(s)

print('dive')
