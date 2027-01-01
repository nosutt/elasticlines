# the siren: an original recording-like air-raid siren (mksiren.py) instead of the beeping oscillators. Runs last, on both games
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read();i=s.index("function siren(){");a=s.index("for(const st of[0,15,34,70]){",i)
    # the whole old loop: match its braces
    k=a+len("for(const st of[0,15,34,70]){");d=1
    while d:d+={'{':1,'}':-1}.get(s[k],0);k+=1
    old=s[a:k];s=s[:a]+"const synth=()=>{"+old+"};WAIL.then(b=>b?audio.decodeAudioData(b.slice(0)):null).then(B=>{if(!B)return synth();for(const[st,v]of[[0,.55],[74,.16]]){const q=audio.createBufferSource(),g=audio.createGain();q.buffer=B;g.gain.value=v;q.connect(g);g.connect(audio.destination);q.start(Math.max(audio.currentTime,t+st))}}).catch(synth);"+s[k:]
    s=s[:i]+"const WAIL=fetch('"+('../island/' if ny else '')+"siren.mp3?v=1').then(r=>r.ok?r.arrayBuffer():null).catch(()=>null);\n"+s[i:];open(F,'w').write(s)
print('siren')
