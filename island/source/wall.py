# what stands in the way on the land side: a painted range or an army line, one see-through wash laid on the land. Made by world/block.py. Runs last, island game only
import json
F='/home/claude/elasticlines/island/index.html';s=open(F).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
k=s.index('const LEVELS={')+len('const LEVELS=');j,n=json.JSONDecoder().raw_decode(s[k:]);H=j['sandyhook'];H['block']=json.load(open('/home/claude/isl/hook_block.json'));H['help']=H['help'].replace('<b>One way to run.</b>','<b>One way to run.</b> The army has closed the strip.',1);s=s[:k]+json.dumps(j,ensure_ascii=False).replace('</','<\\/')+s[k+n:]
R("\nfunction draw(){","""
/* the land side is shut: mountains, or the army */
const WALL=(()=>{const B=LEVEL.block;if(!B||BLAZE)return{draw(){}};const p=prog('in vec2 a;uniform vec4 box;out vec2 t;void main(){t=a;gl_Position=P(mix(box.xy,box.zw,a));}','in vec2 t;uniform sampler2D T;void main(){O=vec4(texture(T,t).rgb,1.);}',['a']),v=vao(()=>{gl.bindBuffer(gl.ARRAY_BUFFER,quad);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0)});let T=null;const im=new Image();
 im.onload=()=>{T=gl.createTexture();gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,T);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.activeTexture(gl.TEXTURE0)};im.src=B.img;
 return{get ok(){return!!T},draw(){if(!T)return;const u=use(p);gl.uniform4f(u.box,...B.box);gl.uniform1i(u.T,3);gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,T);MULT();gl.bindVertexArray(v);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);OVER();gl.activeTexture(gl.TEXTURE0)}}})();
function draw(){""")
R("use(pLand);gl.bindVertexArray(vLand);gl.drawArrays(gl.TRIANGLES,0,lv.length/2);","use(pLand);gl.bindVertexArray(vLand);gl.drawArrays(gl.TRIANGLES,0,lv.length/2);WALL.draw();")
# in the fire the land side is what burns: a live fire from the start, and it gets into the city from there
R("const cxy=c=>" if "const cxy=c=>" in s else "MAP.land.forEach((g,k)=>{for(let t=0;t<g.t.length;t+=3)",("const cxy=c=>" if "const cxy=c=>" in s else "MAP.land.forEach((g,k)=>{for(let t=0;t<g.t.length;t+=3)"))
k=s.index("const onLand=(x,y)=>ground[gcell(x,y)];");s=s[:k]+"""/* a fire across the land side: the cells that burn, how far each is from the city, and the clock each one flares and dies by */
const BLAZE=(()=>{const B=LEVEL.block;if(!B||!B.neck||typeof DID==='undefined'||DID!=='fire')return null;const L=[];for(const P of B.neck){const X=P.map(p=>p[0]),Y=P.map(p=>p[1]);for(let y=Math.floor(Math.min(...Y));y<=Math.max(...Y);y++)for(let x=Math.floor(Math.min(...X));x<=Math.max(...X);x++){const c=gcell(x+.5,y+.5);let on=false;for(let i=0,j=P.length-1;i<P.length;j=i++)if((P[i][1]>y+.5)!==(P[j][1]>y+.5)&&x+.5<(P[j][0]-P[i][0])*(y+.5-P[i][1])/(P[j][1]-P[i][1])+P[i][0])on=!on;if(on&&ground[c])L.push(c)}}return new Set(L)})();
"""+s[k:]
R("const ig=new Float64Array(blocks.length).fill(1e9),from=","if(BLAZE)for(const c of BLAZE)own[c]=-1;const ig=new Float64Array(blocks.length).fill(1e9),from=")
R("const s=blocks.indexOf(homes[Math.random()*homes.length|0]),wa=","const s=BLAZE?(()=>{const N=LEVEL.block.neck.flat(),D=b=>N.reduce((m,p)=>Math.min(m,hyp(p[0]-b.c[0],p[1]-b.c[1])),1e9),Q=homes.map(b=>[D(b),b]).sort((a,b)=>a[0]-b[0]);return blocks.indexOf(Q[Math.random()*Math.min(4,Q.length)|0][1])})():blocks.indexOf(homes[Math.random()*homes.length|0]),wa=")
R("}}doomNew=true},\n   wind()" if "}}doomNew=true},\n   wind()" in s else "*.9*TS+rand(-.8,.8)}doomNew=true},",("}}doomNew=true},\n   wind()" if "}}doomNew=true},\n   wind()" in s else "*.9*TS+rand(-.8,.8)}doomNew=true},"))
R("for(let i=0;i<GW*GH;i++){const t=evT-doom[i];if(t<-1.5||t>24)continue;","for(let i=0;i<GW*GH;i++){const live=BLAZE&&BLAZE.has(i),t=live?(boil*.16+hsh(i,9)*19)%19-1.5:evT-doom[i];if(t<-1.5||t>24)continue;")
R("if(evac)drawDoom();","if(evac||BLAZE)drawDoom();")
R("  const u=use(pDoom);gl.uniform1i(u.D,2);","  if(BLAZE&&!BLAZE.lit){BLAZE.lit=1;for(const c of BLAZE){const[x,y]=cxy(c);doom[c]=-9-14*hsh(c,4)*hsh(c,5)}gl.activeTexture(gl.TEXTURE2);gl.texImage2D(gl.TEXTURE_2D,0,gl.R32F,GW,GH,0,gl.RED,gl.FLOAT,doom);gl.activeTexture(gl.TEXTURE0)}\n  const u=use(pDoom);gl.uniform1i(u.D,2);")
R("DI=DINFO[DID];","DI=DINFO[DID];if(LEVEL.block&&DID==='fire'){LEVEL.help=(LEVEL.help||'').replace('The army has closed the strip.','The strip is on fire.');DI.help=DI.help.replace('It can start on any block, and it jumps','It is already burning on the land side. It gets into the city from there, and jumps').replace('Both are different every game.','The wind is different every game.')}")
R("</style>","/* the daily's name is long, and Safari gave it three lines of room */\n#ui #pick{height:44px;max-height:44px;align-self:end;white-space:nowrap;overflow:hidden}\n</style>",s.count("</style>")) if s.count("</style>")==1 else 1/0
open(F,'w').write(s);print('wall')
