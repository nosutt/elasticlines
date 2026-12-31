# the side lands stand higher than the water: safe to reach, and the paint banks up against them. And a fire that climbs. Runs last.
FIRE=r'''/* a flame: tongues that curl and part, and colour that keeps climbing through them */
const pFire=prog(`in vec2 k;in vec4 s;in vec4 h;in vec4 c;out vec2 w,q;flat out vec3 V;void main(){V=vec3(h.z,c.a,clamp(h.y/1.45,.75,2.4));q=k*2.-1.;q*=vec2(1.35,1.12);w=s.xy+q*h.xy;gl_Position=P(w);}`,`in vec2 w,q;flat in vec3 V;void main(){float S=V.x,Dz=V.z,u=(1.-q.y)*.5,tt=boil*.052+S*9.;if(u<0.)u=0.;
float b=nz(vec2(S*5.3,(u-tt)*.026)).g,X=q.x-(b*.62+.12*sin(u*5.5-tt*5.+S*20.))*u*u*1.25-(S-.5)*.35*u;
float n1=nz(vec2(X*.034*Dz+S*3.1,(u*Dz-tt)*.042)).r,n2=nz(vec2(X*.066*Dz+S*1.7,(u*Dz-tt*1.35)*.080)).g,l1=.40+.10*b,h1=.74+.24*n1,h2=.55+.25*fract(S*31.);
float f=max(.60*pow(max(1.-u,0.),.95)-abs(X),max(.31*pow(max(1.-u/h1,0.),.6)-abs(X+l1+.12*u),.29*pow(max(1.-u/h2,0.),.6)-abs(X-l1+.10*u)));f+=(n1*.38+n2*.24)*(.18+.80*u);float rg=smoothstep(.16,0.,abs(n1+.18*n2+.06))*smoothstep(.22,.75,u);f-=rg*.20+smoothstep(.70,1.08,u)*.40;
float st=dab(vec2((u*Dz-tt*1.25)*.34,X*.15*Dz+S*3.)).r,G=dab(w/15.).g,B=dab(w/22.).b,m=smoothstep(0.,.045,f)*smoothstep(.0,.30,u+n2*.16+n1*.12+.02);
float H=f*2.1+(1.-u)*.42-.20+.40*st+.22*n2,cv=smoothstep(.11,0.,abs(n1-.10+.30*st+.2*n2));
vec3 c=mix(vec3(.82,.17,.09),vec3(.96,.44,.11),smoothstep(.02,.36,H));c=mix(c,vec3(1.,.78,.16),smoothstep(.40,.74,H));c=mix(c,vec3(1.,.95,.62),smoothstep(.86,1.22,H));c=mix(c,H>.62?vec3(1.,.96,.70):vec3(.76,.12,.08),cv*.72);
c=PAPER*1.06*pow(c,vec3(max(.80+.62*exp(-max(f,0.)/.045)+.34*st+.26*G,.3)));float a=m*mix(.95,.80,u);
/* the wet stain round it */
float hl=smoothstep(-.34,.06,f+.14*B)*(1.-m)*smoothstep(0.,.35,u)*smoothstep(1.35,1.,abs(q.x))*.34*(.6+.6*B);vec3 pk=PAPER*vec3(1.,.66,.52);O=vec4(mix(pk,c,m),max(a,hl)*V.y);}`,['k','s','h','c']);
const DR=[.80,.20,.09],DO=[.93,.47,.10],DY=[.98,.76,.20];
function flames(){const big=[],lo=[],dn=BIG?.17:.26;for(let i=0;i<GW*GH;i++){const t=evT-doom[i];if(t<-1.5||t>24)continue;const h=hsh(i);if(h>(t>11?.03:dn))continue;const[x,y]=cxy(i);if(!inView(x,y,14))continue;if(t>11)lo.push([i,x,y]);else{const f=clamp((t+1.5)/12.5,0,1);big.push([x+hsh(i,2)-.5,y,(1.45+1.5*hsh(i,1)**2.2)*(.42+.58*Math.sin(Math.PI*Math.pow(f,.5))),hsh(i,3),i,clamp((1-f)*5,0,1)])}}
  big.sort((a,b)=>a[1]-b[1]);for(const[x,y,z,h,i,al]of big)shape(x,y-z*.88,1,0,z*.74,z*1.18,h,0,FR,al);
  if(sn){use(pFire);gl.bindBuffer(gl.ARRAY_BUFFER,sB);gl.bufferData(gl.ARRAY_BUFFER,sb.subarray(0,sn),gl.STREAM_DRAW);gl.bindVertexArray(vS);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,sn/12);sn=0}
  /* sparks: they rise, drift, wink and go out */
  for(const[x,y,z,h,i,al]of big)for(let k=0;k<5;k++){const a=hsh(i,k+20),e=hsh(i,k+40),ph=(boil*(.016+.018*a)+e)%1,n=Math.floor(boil*(.016+.018*a)+e),r=hsh(i+n*7,k+60);if(hsh(i+k*3,(boil>>1)+k)<.22)continue;const px_=x+(r-.5)*z*(1.3+2.4*ph)+Math.sin(ph*7+a*9)*z*.13,py=y-z*(.7+3.4*ph),s=(.13+.36*hsh(i+n*3,k+80)**3.2)*(1-.4*ph)+px(.55);shape(px_,py,.5-r,1,s*(r<.2?2.1:1),s*(r<.2?.5:.95),0,0,r<.36?DR:r<.72?DO:r<.94?DY:SOOT,clamp(al*(1-ph**4),0,1)*.95)}shapes();
  for(const[i,x,y]of lo){const f=hsh(i,(boil>>1)+i%9);if(f>.35)stamp(x,y,hsh(i,6)*6,.34+.2*f,.30+.2*f,1,f>.7?AMB:FO,.45+.45*f,hsh(i,7))}for(let j=0;j<sn;j+=12){sb[j+8]*=.96;sb[j+9]*=.9;sb[j+10]*=.8}stamps(0,1)}
'''
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    def R(a,b,n=1):
        global s
        assert s.count(a)==n,(F,a[:70],s.count(a));s=s.replace(a,b)
    # safe
    R("const bad=(x,y,pad=0)=>{if(DP(y)<front+pad)","const HIGH=DID==='flood'||DID==='waves',bad=(x,y,pad=0)=>{if(HIGH&&onLand(x,y)>1)return false;if(DP(y)<front+pad)")
    R("deadly=(x,y)=>{if(DP(y)<front)","deadly=(x,y)=>{if(HIGH&&onLand(x,y)>1)return false;if(DP(y)<front)")
    # how far from the bank of the high ground: over the water plus, up on the land minus
    i=s.index("const S=edt(L,w,h)")
    R("gl.drawArrays(gl.TRIANGLES,0,lv.length/2)});for(let i=0;i<L.length;i++)L[i]=1-L[i];","""gl.drawArrays(gl.TRIANGLES,0,lv.length/2)});let bk=null;if(HIGH){const up=shot(pLand,()=>{gl.bindVertexArray(vLand);let o=0;for(const g of MAP.land){let hi=0,lo=0;for(let t=0;t<g.t.length;t+=3){const[a,b,c]=[0,1,2].map(i=>g.p[g.t[t+i]]),x=(a[0]+b[0]+c[0])/3,y=(a[1]+b[1]+c[1])/3;if(x<GX||x>GX+GW||y<GY||y>GY+GH)continue;const k=onLand(x,y);if(k>1)hi++;else if(k===1)lo++}if(hi>lo)gl.drawArrays(gl.TRIANGLES,o,g.t.length);o+=g.t.length}}),A=edt(up.slice(),w,h);for(let i=0;i<up.length;i++)up[i]=1-up[i];const C=edt(up,w,h);bk=(i)=>clamp(128+(C[i]-A[i])/R/12*127,0,255)}for(let i=0;i<L.length;i++)L[i]=1-L[i];""")
    R("o[i*4+3]=255}","o[i*4+2]=bk?bk(i):255;o[i*4+3]=255}")
    R("vec3 tide(vec2 w,float d,out","float bank(vec2 w){return(texture(pools,vec2((w.x-pbox.x)/pbox.z,1.-(w.y-pbox.y)/pbox.w)).b*2.-1.)*12.;}\nvec3 tide(vec2 w,float d,out")
    R("float x=d+M*1.6+B*.8+G*.25+.8,on=","float hb=bank(w),hw=hb+M*.8+B*.5+N*.7+G*.15,x=min(d+M*1.6+B*.8+G*.25+.8,hw<0.?3.+hw*1.25:3.+hw*5.2),on=")
    R("L=PAPER;A=on*.46;","rim+=.55*exp(-abs(hb+.15)/.30)*step(hb,11.)*smoothstep(1.,4.,d);L=PAPER;A=on*.46;")
    i=s.index("function flames(){");j=s.index("const ringOf=",i);s=s[:i]+FIRE+s[j:]
    open(F,'w').write(s)
print('bank and fire')
