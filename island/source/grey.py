# a block is blue while people are inside and drains from the top to an empty grey. Purple shelter is untouched. Both games
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    R("a block is red while people are inside and drains to blue from the top","a block is blue while people are inside and drains to grey from the top")
    R("vec3 blue=mix(vec3(.555,.735,.905),vec3(.665,.805,.925),B.x),c=blue;","vec3 full=mix(vec3(.400,.640,.890),vec3(.520,.725,.920),B.x),c=mix(full,mix(vec3(.610,.625,.625),vec3(.700,.710,.700),B.x),hot);")
    R("vec3 red=mix(vec3(.80,.27,.25),vec3(.90,.42,.36),B.x);float H9","float H9")
    R("c=mix(c,mix(red,vec3(.93,.72,.70),.45),film*(1.-k));c=mix(c,red,k);","c=mix(c,mix(full,vec3(.74,.84,.93),.45),film*(1.-k));c=mix(c,full,k);")
    R("A red circle shows where the next one lands.","A yellow circle shows where the next one lands.");R("A red circle shows where each one will land.","A yellow circle shows where each one will land.")
    if ny:
        R("in vec2 w;void main(){vec2 q=w*kz;float h=nz(q/150.).a*.75+nz(q/47.).a*.35;O=vec4(PAPER,1.);{","in vec2 w;uniform float hot;void main(){vec2 q=w*kz;float h=nz(q/150.).a*.75+nz(q/47.).a*.35;O=vec4(PAPER,1.);{")
        R("wash(vec3(.62,.78,.91),w*1.7,h)","wash(mix(vec3(.62,.78,.91),vec3(.73,.74,.73),hot),w*1.7,h)")
        R("  use(pLand);gl.bindVertexArray(vLand);","  gl.uniform1f(use(pLand).hot,evac?1:0);gl.bindVertexArray(vLand);")
    open(F,'w').write(s);print('grey',ny)
