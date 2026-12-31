# trains keep to one track. They run as far as there is a stop to serve, then drive back the other way. Runs after art.py, on both games.
import re
JS=r'''/* ---------- running the trains. Every train belongs to one track and stays on it. t.s is its middle, t.d the way it is going ---------- */
const OFFMAP=%FAR%;const hop=(l,q)=>{const h=trainLen()/2;return clamp(q.s,l.out0?-1e9:Math.min(h,l.len/2),l.out1?1e9:Math.max(l.len-h,l.len/2))};
/* the stops worth going to, right now */
const serves=l=>l.S.filter(q=>q.on&&!(evac&&(bad(q.st.x,q.st.y,4)||q.cut)));
/* how far a train going this way should go: to the last stop that is open, or off the map if that is the shorter way out from there */
function bound(l,d){const A=l.A,far=x=>x>0?l.len+OFFMAP:-OFFMAP,o1=d>0?l.out1:l.out0,o0=d>0?l.out0:l.out1;if(!A.length)return o1?far(d):null;
  const e=A.reduce((a,q)=>(q.s-a.s)*d>0?q:a);if(o1&&(!o0||(d>0?l.len-e.s:e.s)<=(d>0?e.s:l.len-e.s)))return far(d);return hop(l,e)}
const turned=l=>{for(const x of l.X)if(x.lock.by&&x.lock.by.l===l)x.lock.by=null};
function flip(l,k){for(const t of l.trains)if(t.k===k&&!t.lost){t.d=-t.d;t.v=0;t.done=0;t.fresh=1;t.ghost=0;if(evac)for(const r of t.riders)if(r)r.goal=0}l.hold[k]=0;turned(l)}
/* a track turns round once every train on it has gone as far as it needs to */
function dispatch(l,dt){l.A=serves(l);l.hold=l.hold||[0,0];for(const k of[0,1]){const G=l.trains.filter(t=>t.k===k&&!t.lost);if(!G.length)continue;const d=G[0].d;l.B=l.B||[];l.B[k]=bound(l,d);
    if(!G.every(t=>t.done&&t.dwell<=0)){l.hold[k]=0;continue}if(!l.A.length&&(l.B[k]!==null||!(l.out0||l.out1)))continue;/* nothing open: wait there */
    l.hold[k]+=dt;if(l.hold[k]>.4)flip(l,k)}}
function allOff(t,l){const c=t.cars[2]||t.cars[0],n=nearNode(c.x,c.y,k=>!bad(NX[k],NY[k],3)&&adj[k].some(e=>!wet[e]));if(n<0||hyp(NX[n]-c.x,NY[n]-c.y)>=9)return;for(const r of t.riders)if(r){unmark(r);r.bw=null;r.at=null;r.t=null;r.e=undefined;r.n=n;r.st='mill';r.w=rand(0,.8);r.fresh=0;r.walks=1}t.riders=[];if(!l.told){l.told=1;say(`The ${lname(l)} line is cut off. Everyone is getting off.`,4)}}
'''
def shuttle(f,ny):
    s=open(f).read();assert 'OFFMAP' not in s
    def R(a,b,n=1):
        nonlocal s;assert s.count(a)==n,(f,s.count(a),a[:110]);s=s.replace(a,b)
    def cut(a,b,new,incl=True):
        nonlocal s;assert s.count(a)==1,(f,s.count(a),a[:90]);i=s.index(a);j=s.index(b,i)+(len(b) if incl else 0);s=s[:i]+new+s[j:]
    # where trains start: spread along their own track
    s,n=re.subn(r"const t=\{l,u:\(k\+\.25\)/n\*2\*l\.len,",r"const m=(n+1-k%2)>>1,t={l,k:k%2,d:k%2?-1:1,done:0,s:((k>>1)+(k%2?.62:.38))/m*l.len,",s);assert n==1
    R("const tpos=t=>t.u<t.l.len?{s:t.u,d:1}:{s:2*t.l.len-t.u,d:-1};","const tpos=t=>({s:t.s+t.d*trainLen()/2,d:t.d});")
    cut("/* a train that leaves the map rides on","};\n","",True)
    tr='track(' if not ny else 'track(l,'
    R("function placeTrain(t){const l=t.l,p=tseen(t),off=%sp.d<0)*(t.swT>0?1-2*Math.max(0,t.swT)/1.1:1);"%tr,"function placeTrain(t){const l=t.l,p={s:t.s+trainLen()/2,d:1},off=%st.k);"%tr)
    R("const p=tseen(t);if((p.d<0)!==!!back)continue;","if(t.k!==back)continue;const p=tpos(t);")
    R("function moveTrain(t,dt){if(t.swT>0)t.swT-=dt;if(t.lost)return;const l=t.l,L=l.len,p=tpos(t),len=trainLen();",JS.replace('%FAR%','20' if not ny else '34')+"function moveTrain(t,dt){if(t.lost)return;const l=t.l,L=l.len,len=trainLen();if(!l.out0)t.s=Math.max(t.s,len/2);if(!l.out1)t.s=Math.min(t.s,L-len/2);const p=tpos(t);")
    R("if(evac&&!t.away&&t.cars[1]&&deadly(","if(evac&&t.s>0&&t.s<L&&t.cars[1]&&deadly(")
    R("t.dwell-=dt;if(t.away&&t.dwell<=0){t.away=0;t.ghost=0;t.v=7;return}","t.dwell-=dt;")
    R("let lim=1e9,stop=null;for(const q of l.S){if(!q.on||q===t.last||evac&&(bad(q.st.x,q.st.y,4)||q.cut))continue;const d=(q.s-p.s)*p.d+len/2;if(d>=0&&d<lim){lim=d;stop=q}}",
      "let lim=1e9,stop=null;for(const q of l.A){if(q===t.last||t.fresh&&t.last&&Math.abs(hop(l,q)-hop(l,t.last))<3)continue;const d=(hop(l,q)-t.s)*t.d;if(d>=-.05&&d<lim){lim=Math.max(0,d);stop=q}}\n  /* go no further than there is any reason to */\n  const B=l.B[t.k],eb=B===null?0:(B-t.s)*t.d;t.done=0;if(eb<=.08&&!(stop&&lim<=.08)){t.done=1;t.v=0;if(evac&&!l.A.length&&!l.out0&&!l.out1&&t.riders.some(Boolean)){allOff(t,l);t.dwell=1.5}return}if(eb<lim-.02){lim=eb;stop=null}")
    cut("for(const o of l.trains)if(o!==t&&!(o.lost)){let d=o.u-t.u;","stop=null}}}","for(const o of l.trains)if(o!==t&&o.k===t.k&&!o.lost){const d=(o.s-t.s)*t.d;if(d>0&&d<len*3+4){const g=Math.max(0,d-len*1.13);if(g<lim){lim=g;stop=null;if(g<.6&&o.done)t.done=1}}}if(t.done)t.v=Math.min(t.v,1);")
    R("turnBack(t,p,len);if(t.dwell>0)return;for(const r of t.riders)if(r)r.goal=0;t.v=0;t.last=null;for(const x of l.X)if(x.lock.by===t)x.lock.by=null;return}" if ny else "turnBack(t,p,len);if(t.dwell>0)return;t.v=0;t.last=null;for(const x of l.X)if(x.lock.by===t)x.lock.by=null;return}","turnBack(t);return}")
    # out of the city they open up
    R("const vt=Math.min(evac?%s,"%('8:6.5' if not ny else '7:5'),"const cx=t.cars[1]?t.cars[1].x:50,vt=Math.min(%s?14:evac?%s,"%(('cx<-4||cx>104','8:6.5') if not ny else ('cx<2','7:5')))
    R("const u0=t.u;t.u+=t.v*dt;","const s0=t.s;t.s+=t.d*t.v*dt;")
    R("Math.abs(t.last.s-tpos(t).s)>len+1","Math.abs(hop(l,t.last)-t.s)>len*.6+1")
    R("len*.6+1)t.last=null;","len*.6+1)t.last=null,t.fresh=0;")
    if ny:R("layover:30","layover:8")
    i=s.index("  if(u0<L&&t.u>=L||t.u>=2*L){");j=s.index("t.riders=[]}}",i)+len("t.riders=[]}}")
    s=s[:i]+"  if(l.out1&&s0<L&&t.s>=L||l.out0&&s0>0&&t.s<=0){t.ghost=t.riders.slice();for(const r of t.riders)if(r){if(evac)freed(r,'train');else{r.at=null;goInside(r,homes[rnd()*homes.length|0].node,rand(3,12))}}t.riders=[]}}"+s[j:]
    i=s.index("function turnBack(t,p,len){");j=s.index("t.riders=N}",i)+len("t.riders=N}")
    s=s[:i]+"""function turnBack(t){const l=t.l,held=T-(t.tb===undefined?-99:t.tb)<5;/* danger at both ends: it stays put and lets everyone off */
  if((held&&!(BIG&&DID==='flood')||DID!=='flood'&&!goes(l,t.s,-t.d))&&t.riders.some(Boolean))allOff(t,l);
  if(held){t.v=0;t.dwell=1.5;return}for(const o of l.trains)if(o.k===t.k)o.tb=T;flip(l,t.k);t.last=null}"""+s[j:]
    R("for(const t of trains){moveTrain(t,dt);placeTrain(t)}","for(const l of lines)dispatch(l,dt);for(const t of trains){moveTrain(t,dt);placeTrain(t)}")
    R("if(t.ghost&&t.away&&tseen(t).out)t.ghost","if(t.ghost)t.ghost");R("k*2.6+t.u)","k*2.6+t.s*.6)")
    assert 'tseen' not in s and '.away' not in s and 'swT' not in s
    open(f,'w').write(s);print('shuttle',f)
if __name__=='__main__':
    shuttle('/home/claude/elasticlines/island/index.html',False);shuttle('/home/claude/nyc2/out/index.html',True)
