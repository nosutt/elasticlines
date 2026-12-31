# the score dial: green for the living, a red slice for the dead. Every death flies up into it. And the crab icon. Runs last.
DIAL=r'''/* ---------- the dial: everyone who dies flies up and pushes the red slice wider ---------- */
const DIAL=(()=>{const c=document.createElement('canvas');c.id='fly';c.setAttribute('aria-hidden','true');document.body.append(c);const g=c.getContext('2d'),R=40,TOP=-Math.PI/2;let F=[],got=0,fly=0,val=0,vel=0,bump=0,on=false,last=0,at0=null,owe=0,end=null,art=null,W=0,H=0,D=1;
 /* two rounds of paint, from the same brush as everything else */
 const im=new Image();im.onload=()=>{try{const n=264,b=document.createElement('canvas');b.width=b.height=n;const q=b.getContext('2d',{willReadFrequently:true});q.drawImage(im,512+128,128,256,256,0,0,n,n);const S=q.getImageData(0,0,n,n).data,mk=(col,sd)=>{const o=document.createElement('canvas');o.width=o.height=n;const x=o.getContext('2d'),I=x.createImageData(n,n);for(let j=0;j<n;j++)for(let i=0;i<n;i++){const k=(j*n+i)*4,dx=i-n/2+.5,dy=j-n/2+.5,a=Math.atan2(dy,dx),r=Math.hypot(dx,dy),e=n*.472*(1+.016*Math.sin(a*3+sd)+.012*Math.sin(a*7+sd*2)+.007*Math.sin(a*17+sd))+(S[((n-1-j)*n+i)*4]/255-.4)*3-r,side=.5+.5*Math.cos(a-1.1-sd),p=.50+.75*(S[k]/255-.25)+.75*Math.exp(-Math.max(e,0)/(n*.022))+.55*side*Math.exp(-Math.max(e,0)/(n*.13));for(let m=0;m<3;m++)I.data[k+m]=[236,221,196][m]*Math.pow(col[m],p);I.data[k+3]=255*Math.max(0,Math.min(1,e/1.6))}x.putImageData(I,0,0);return o};art=[mk([.30,.66,.36],.4),mk([.88,.18,.16],2.1)];wake()}catch(e){}};im.src='%ART%tips.jpg?v=2';
 const size=()=>{const w=innerWidth,h=innerHeight,d=Math.min(devicePixelRatio||1,2);if(w!==W||h!==H||d!==D){W=w;H=h;D=d;c.width=Math.round(w*d);c.height=Math.round(h*d);c.style.width=w+'px';c.style.height=h+'px'}},home=()=>{const l=$('legend').getBoundingClientRect();return[l.left+2+R,l.top-2*R-6+R]},total=()=>goal0||1;
 const shown=()=>{const dead=Math.round(val);return dead<=0?100:dead>=total()?0:pct(total()-dead,total())};
 function put(x,y,n,wait,who){const[a,b]=home();x=Math.max(-30,Math.min(W+30,x));y=Math.max(-20,Math.min(H+30,y));const s=Math.random()<.5?-1:1;fly+=n;F.push({n,who,t:-wait,T:1.25+Math.random()*.75+Math.hypot(x-a,y-b)/1500,p:[x,y,x+s*(20+Math.random()*70),y-60-Math.random()*110,a+50+Math.random()*90,b+110+Math.random()*130],r:Math.max(2,Math.min(8,Z.dot*1.25*cssu))})}
 /* the red dot itself lifts off: it leaves the map the moment it starts to fly, from where it is and at the size it is */
 function launch(d){const q=where(d.who[0]),dx=q[0]-d.p[0],dy=q[1]-d.p[1];if(q[0]>-30&&q[0]<W+30&&q[1]>-20&&q[1]<H+30)for(const i of[0,2]){d.p[i]+=dx;d.p[i+1]+=dy}d.r=Math.max(2,Math.min(8,Z.dot*1.25*cssu));for(const p of d.who)gone(p);d.who=null}
 const gone=p=>{p.hid=1;p.w=Math.min(p.w,.01);dirty=true};
 const where=p=>{const q=seen(p.x,p.y),d=dpr();return[sheetX+q[0]/d,q[1]/d]};
 /* find who has just died. Whatever the count says and nobody saw leaves from the last place somebody died, so the dial is never off */
 function scan(){const N=[];for(const p of people)if(p.st==='swim'&&!p.flew){p.flew=1;N.push(p)}let need=Math.max(0,lost-got-fly);if(N.length&&need>0){const m=Math.min(N.length,170,need),step=N.length/m;for(let i=0;i<m;i++){const grp=N.slice(Math.floor(i*step),Math.max(Math.floor(i*step)+1,Math.floor((i+1)*step))),p=grp[0],w=Math.floor((i+1)*need/m)-Math.floor(i*need/m);if(!w){grp.forEach(gone);continue}const q=where(p);at0=q;put(q[0],q[1],w,.12+Math.random()*Math.min(.75,.08+m*.010),grp)}owe=0}else if(N.length)N.forEach(gone);if(0){}else if(need>0){if(++owe>10){const q=at0||[W/2,H*.6];put(q[0],q[1],need,0);owe=0}}else owe=0;if(F.length)wake()}
 function draw(){size();g.setTransform(D,0,0,D,0,0);g.clearRect(0,0,W,H);if(!art)return;const[x,y]=home(),r=R*(1+bump*.09),f=Math.max(0,Math.min(1,val/total())),a=f*TAU;g.drawImage(art[0],x-r,y-r,2*r,2*r);
  if(f>.0005){g.save();g.beginPath();if(f<.9995){const edge=(b,s)=>{for(let i=0;i<=8;i++){const u=s>0?i/8:1-i/8,w=Math.sin(u*7+b*3)*1.1*u+Math.sin(u*15+b)*.5*u,l=u*r*1.05;g.lineTo(x+Math.cos(b)*l-Math.sin(b)*w,y+Math.sin(b)*l+Math.cos(b)*w)}};edge(TOP,1);for(let i=1;i<24;i++){const b=TOP+a*i/24;g.lineTo(x+Math.cos(b)*r*1.12,y+Math.sin(b)*r*1.12)}edge(TOP+a,-1);g.closePath()}else g.arc(x,y,r*1.1,0,TAU);g.clip();g.drawImage(art[1],x-r,y-r,2*r,2*r);g.restore()}
  for(const d of F)if(d.t>0)for(let k=2;k>=0;k--){const q=spot(d,d.t-k*.035);g.globalAlpha=[1,.42,.2][k];g.fillStyle=k?'#D0402F':'#C4182B';g.beginPath();g.arc(q[0],q[1],q[2]*(1-k*.18),0,TAU);g.fill()}g.globalAlpha=1;
  g.fillStyle='#FFF8E8';g.font='bold 21px Georgia,serif';g.textAlign='center';g.textBaseline='middle';g.fillText(shown()+'%',x,y+1)}
 function spot(d,t){const u=Math.max(0,Math.min(1,t/d.T)),e=u*u*(1.9-.9*u),v=1-e,[hx,hy]=home(),b=TOP+Math.min(.999,val/total())*TAU,p=d.p,X=hx+Math.cos(b)*R*.62,Y=hy+Math.sin(b)*R*.62,m=(a,q,z,w)=>v*v*v*a+3*v*v*e*q+3*v*e*e*z+e*e*e*w;return[m(p[0],p[2],p[4],X),m(p[1],p[3],p[5],Y),d.r+(2.1-d.r)*e]}
 function tick(dt){for(let i=F.length;i--;){const d=F[i];d.t+=dt;if(d.t>=0&&d.who)launch(d);if(d.t>=d.T){got+=d.n;fly-=d.n;vel+=d.n*1.5;bump=Math.min(1,bump+.22);F.splice(i,1)}}/* each one shoves the edge, and it settles where it belongs */vel+=((got-val)*70-vel*13)*dt;val+=vel*dt;if(Math.abs(got-val)<.4&&Math.abs(vel)<2){val=got;vel=0}val=Math.max(0,val);bump*=Math.exp(-dt*7);
  if(end&&(end.t-=dt,!F.length&&val===got||end.t<0)){got=end.dead;fly=0;F=[];val=got;vel=0;const f=end.done;end=null;draw();setTimeout(f,420)}return F.length>0||val!==got||bump>.01||!!end}
 function wake(){if(on)return;on=true;last=performance.now();requestAnimationFrame(function f(now){const dt=Math.min(.05,(now-last)/1000);last=now;const more=tick(dt);draw();if(more)requestAnimationFrame(f);else on=false})}
 /* the end: everyone still on the map goes too, then the dial reads the final score exactly */
 function finale(dead,spots,done){const need=Math.max(0,dead-got-fly),m=Math.min(need,spots.length,150);for(let i=0;i<m;i++){const q=where(spots[Math.floor(i*spots.length/m)]),w=Math.floor((i+1)*need/m)-Math.floor(i*need/m);if(w)put(q[0],q[1],w,Math.random()*.9)}if(!m&&need){const q=at0||[W/2,H*.6];put(q[0],q[1],need,0)}end={dead,t:4,done};wake()}
 addEventListener('resize',()=>{size();draw()});size();return{scan,finale,draw,tick,wake,get state(){return{got,fly,val,n:F.length,shown:shown()}}}})();
'''
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    def R(a,b,n=1):
        global s
        assert s.count(a)==n,(F,a[:80],s.count(a));s=s.replace(a,b)
    R("let warned=false;ready=1;\n",DIAL.replace('%ART%','../island/art/' if ny else 'art/')+"let warned=false;ready=1;\n")
    R("if(evac){showClock();","if(evac){if(!over)DIAL.scan();showClock();")
    R("$('result').hidden=false;showScores()","{const S=[];for(const b of homes)if(!b.gone&&b.n>0)for(let i=0;i<Math.min(6,b.n);i++)S.push({x:b.c[0]+(rnd()-.5)*3,y:b.c[1]+(rnd()-.5)*3});for(const q of people)if(q.st!=='out'&&q.st!=='gone'&&q.st!=='swim')S.push({x:q.x,y:q.y});DIAL.finale(goal0-safe,S,()=>{$('result').hidden=false})}showScores()")
    R("for(const p of people)if(p.st==='swim'){const r","for(const p of people)if(p.st==='swim'&&!p.hid){const r")
    R("window.G={","window.G={DIAL,")
    R("</style>","#fly{pointer-events:none;z-index:5}#ui #legend{top:calc(max(10px,env(safe-area-inset-top)) + 86px)}#result,#help{z-index:6}</style>")
    k=s.index("</title>")+8;s=s[:k]+'<link rel="apple-touch-icon" href="icon-180.png?v=3"><link rel="icon" type="image/png" sizes="192x192" href="icon-192.png?v=3">'+s[k:]
    open(F,'w').write(s)
print('dial and icon')
