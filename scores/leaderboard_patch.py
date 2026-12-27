import json,os
d=open('draw.js').read();b=open('build.py').read()
def rd(a,x,n=1):
    global d;assert d.count(a)==n,('draw',d.count(a),a[:90]);d=d.replace(a,x)
def rb(a,x,n=1):
    global b;assert b.count(a)==n,('page',b.count(a),a[:90]);b=b.replace(a,x)
cfg=json.load(open('/home/claude/scores/config.json')) if os.path.exists('/home/claude/scores/config.json') else dict(url='',key='')
rd("$('share').onclick=","""/* today's best. The key is meant to be public: it can only start a game, hand in a score and read the list */
const SCORES="""+json.dumps(cfg)+""",MAPID=PLACE==='New York'?'nyc':'island';let runId=null;
async function ask(name,body){const c=new AbortController(),t=setTimeout(()=>c.abort(),9000);try{const r=await fetch(`${SCORES.url}/rest/v1/rpc/evacuate_${name}`,{method:'POST',signal:c.signal,headers:{apikey:SCORES.key,'Content-Type':'application/json'},body:JSON.stringify(body)}),j=await r.json();if(!r.ok)throw Error(j.message||'offline');return j}finally{clearTimeout(t)}}
function newRun(){runId=SCORES.url?ask('start',{p_map:MAPID}).catch(()=>null):null}
function listScores(top,mine){const o=$('top10');o.textContent='';if(!top.length){const l=document.createElement('li');l.textContent='No scores yet today. Be the first.';o.append(l)}top.forEach((s,i)=>{const l=document.createElement('li');if(i===mine)l.className='me';for(const t of[i+1+'.',s.initials,Math.round(100*s.safe/s.total)+'%',(s.safe*K.each).toLocaleString('en-US')]){const e=document.createElement('span');e.textContent=t;l.append(e)}o.append(l)})}
async function showScores(){if(!SCORES.url)return;$('scores').hidden=false;$('enter').hidden=true;$('say10').textContent='Loading today\\'s scores.';try{const id=await runId,top=await ask('top',{p_map:MAPID});listScores(top,-1);const good=safe>0&&(top.length<10||safe>top[9].safe);$('say10').textContent=good&&id?'You made today\\'s top 10. Enter your initials.':'';$('enter').hidden=!(good&&id)}catch(e){$('say10').textContent='Today\\'s scores can\\'t load right now.'}}
$('enter').onsubmit=async e=>{e.preventDefault();const v=$('ini').value.toUpperCase().replace(/[^A-Z]/g,''),b=$('enter').querySelector('button');if(v.length!==3){$('say10').textContent='Three letters, please.';return}b.disabled=true;try{const r=await ask('submit',{p_run:await runId,p_initials:v,p_safe:safe});$('ini').blur();$('enter').hidden=true;$('say10').textContent=`You're number ${r.rank} today.`;listScores(r.top,r.rank-1);try{localStorage.setItem('evac-initials',v)}catch(e){}}catch(x){$('say10').textContent=/letters/.test(x.message)?x.message[0].toUpperCase()+x.message.slice(1)+'.':'That score didn\\'t save. Try again.'}b.disabled=false};
$('ini').oninput=()=>{$('ini').value=$('ini').value.toUpperCase().replace(/[^A-Z]/g,'').slice(0,3)};try{$('ini').value=localStorage.getItem('evac-initials')||''}catch(e){}
$('share').onclick=""")
rd("$('hint').classList.remove('on');$('result').hidden=false}","$('hint').classList.remove('on');$('result').hidden=false;showScores()}")
rd("$('evacuate').onclick=()=>{left=K.time;","$('evacuate').onclick=()=>{newRun();left=K.time;")
rd("!e.target.closest('#help'))","!e.target.closest('#help,#result'))")
rd("if(e.key===' '&&evac&&e.target.tagName!=='BUTTON')","if(e.key===' '&&evac&&!/BUTTON|INPUT/.test(e.target.tagName))")
rb('<button id="share">Share my score</button>','<div id="scores" hidden><h3>Today&#8217;s top 10</h3><p id="say10" aria-live="polite"></p><form id="enter" hidden><input id="ini" maxlength="3" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Your initials" placeholder="AAA"><button>Save</button></form><ol id="top10"></ol></div><button id="share">Share my score</button>')
rb("#ui #replay{margin-bottom:8px}","""#result>div{max-height:100%;overflow:auto;touch-action:pan-y;overscroll-behavior:contain}#scores{border-top:1.5px solid #17110F;margin:0 0 14px;padding-top:11px}#scores[hidden],#enter[hidden]{display:none}#scores h3{margin:0 0 4px;font-size:20px}#say10{margin:0 0 7px;font-size:16px}#say10:empty{display:none}
#enter{display:flex;gap:8px;margin-bottom:9px}#ini{box-sizing:border-box;width:112px;height:46px;border:1.5px solid #17110F;border-radius:10px;background:#FFF9EC;color:#17110F;font:bold 25px/1 "Courier New",monospace;letter-spacing:7px;text-align:center;text-transform:uppercase;padding:0 0 0 7px}#ui #result #enter button{flex:1;width:auto;margin:0;background:#17110F;color:#F6EEDD}
#top10{list-style:none;margin:0;padding:0;font-size:16px}#top10 li{display:grid;grid-template-columns:27px 52px 50px 1fr;padding:3px 5px;font-variant-numeric:tabular-nums}#top10 li:only-child:not(:has(span)){display:block}#top10 li span:nth-child(2){font-weight:bold;letter-spacing:1px}#top10 li span:last-child{text-align:right}#top10 li.me{background:#F2C200;border-radius:6px}
#ui #replay{margin-bottom:8px}""")
open('draw.js','w').write(d);open('build.py','w').write(b)
