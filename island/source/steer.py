# vehicles face the way they go. Runs last.
for F in('/home/claude/elasticlines/island/index.html','/home/claude/nyc2/out/index.html'):
    s=open(F).read()
    def R(a,b,n=1):
        global s
        assert s.count(a)==n,(F,a[:70],s.count(a));s=s.replace(a,b)
    i=s.index('function turn(v,dx,dy,k){');j=s.index('\n',i)
    s=s[:i]+"function turn(v,dx,dy,k){if(hyp(dx,dy)<1e-4)return;/* swing round by angle, so straight behind is never a dead spot */const a=Math.atan2(v.ux*dy-v.uy*dx,v.ux*dx+v.uy*dy),m=Math.abs(a),t=Math.sign(a)*Math.min(m,Math.max(m*k,k*.6)),c=Math.cos(t),q=Math.sin(t),x=v.ux*c-v.uy*q,y=v.ux*q+v.uy*c,r=hyp(x,y)||1;v.ux=x/r;v.uy=y/r}"+s[j:]
    # boats and helicopters point the nose first, then go
    import re
    m=re.findall(r"const P=v\.leg,left2=P\.len-v\.s,top=(v\.kind==='boat'\?\(evac\?[\d.]+:[\d.]+\):\(evac\?[\d.]+:[\d.]+\));",s);assert len(m)==1,(F,m)
    R("const P=v.leg,left2=P.len-v.s,top="+m[0]+";","const P=v.leg,left2=P.len-v.s;let j=0;while(j<P.length-2&&P.L[j+1]<v.s)j++;const hx=P[j+1][0]-P[j][0],hy=P[j+1][1]-P[j][1],nose=(v.ux*hx+v.uy*hy)/(hyp(hx,hy)||1),top=("+m[0]+")*clamp((nose-.45)/.45,.004,1);")
    R("Math.sqrt(2*7*Math.max(0,left2))+.5)-v.v","(Math.sqrt(2*7*Math.max(0,left2))+.5)*(nose<.45?.01:1))-v.v")
    # a track with a train on it does not get shoved aside
    R("if(on||x.live){const A=Z.tW*1.9;","if(on||x.live){const held=l.trains.some(t=>!t.lost&&Math.abs(t.s-x.s)<len+Z.tW*11),A=held?0:Z.tW*1.9;if(held){const f=Math.exp(-dt*7);x.ax*=f;x.ay*=f;x.vx*=f;x.vy*=f}")
    open(F,'w').write(s)
print('steering')
