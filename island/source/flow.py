# water only ever moves forward, at a steady pace; the second wave rolls in from the open sea. Runs last.
import re
for F in('/home/claude/elasticlines/island/index.html','/home/claude/nyc2/out/index.html'):
    s=open(F).read()
    s,n=re.subn(r"\+3(?:\.2)?\*Math\.sin\(k\*42\)\+1\.[56]\*Math\.sin\(k\*97\)","+.9*Math.sin(k*42)+.3*Math.sin(k*97)",s);assert n>=1,(F,n)
    a="doom[i]=l<0?125*TS:(125+";assert s.count(a)==1;s=s.replace(a,"doom[i]=l<0?(125+l*.4)*TS:(125+")
    a="evT>112*TS";assert s.count(a)==1;s=s.replace(a,"evT>100*TS")
    open(F,'w').write(s)
print('flow')
