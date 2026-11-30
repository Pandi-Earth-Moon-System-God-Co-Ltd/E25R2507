'use strict';
/* Imported meshes: preflight textures, exclusive native/mesh selection, batched LOD. */
(function(){
  const source=()=>window.KenneyAssets||{};
  const external=()=>window.ExternalRenderAssets||{};
  let gl=null,program=null,loc={},instanceBuffer=null,initFailed=false;
  let cache=new Map(),textures=new Map(),groups=new Map(),seen=new Set();
  const stats={models:0,draws:0,assets:0,lod:0,pending:0,failed:0,triangles:0};
  const vertex=`attribute vec3 aPosition;
attribute vec3 aNormal;
attribute vec2 aUV;
attribute vec4 aTransform;
attribute vec2 aStyle;
attribute vec4 aJoint;
attribute vec4 aWeight;
uniform float uSkin;
uniform vec4 uBones[69];
vec3 bonePoint(float j,vec4 v){int k=int(j)*3;return vec3(dot(uBones[k],v),dot(uBones[k+1],v),dot(uBones[k+2],v));}
uniform mat4 uVP;
uniform float uTime;
uniform float uAnimate;
uniform float uImpostor;
uniform vec3 uCam;
uniform vec3 uAmbient;
uniform vec3 uSun;
uniform vec3 uSunDir;
uniform vec3 uLightPos[6];
uniform float uLightPower[6];
uniform float uLightCount;
uniform float uFogNear;
uniform float uFogDensity;
varying vec2 vUV;
varying vec3 vLight;
varying float vFog;
varying float vFade;
void main(){
  vec3 pos=aPosition;
  vec3 normal=aNormal;
  if(uSkin>0.5){
    vec4 p=vec4(aPosition,1.0),n=vec4(aNormal,0.0);
    pos=bonePoint(aJoint.x,p)*aWeight.x+bonePoint(aJoint.y,p)*aWeight.y+bonePoint(aJoint.z,p)*aWeight.z+bonePoint(aJoint.w,p)*aWeight.w;
    normal=bonePoint(aJoint.x,n)*aWeight.x+bonePoint(aJoint.y,n)*aWeight.y+bonePoint(aJoint.z,n)*aWeight.z+bonePoint(aJoint.w,n)*aWeight.w;
  }
  if(uAnimate>0.5){
    float phase=sin(uTime*3.3+aTransform.x*0.41+aTransform.z*0.52);
    pos.x+=phase*0.025*clamp(2.0-pos.y,0.0,1.0);
    pos.y+=abs(phase)*0.014;
  }
  float c=cos(aStyle.x),s=sin(aStyle.x);
  vec3 world=aTransform.xyz+aTransform.w*vec3(pos.x*c-pos.z*s,pos.y,pos.x*s+pos.z*c);
  vec3 n=normalize(vec3(normal.x*c-normal.z*s,normal.y,normal.x*s+normal.z*c));
  float ndl=mix(max(0.0,dot(n,uSunDir)),0.6,uImpostor);
  vLight=uAmbient+ndl*uSun;
  for(int i=0;i<6;i++){
    float w=step(float(i)+0.5,uLightCount);
    vec3 d=uLightPos[i]-world;float dist=length(d);
    float att=clamp(1.0-dist/max(uLightPower[i],0.001),0.0,1.0);
    float up=clamp(0.7+d.y*0.3/(dist+0.001),0.0,1.0);
    vLight+=vec3(1.0,0.72,0.42)*att*(0.35+0.65*att)*up*1.7*w;
  }
  vUV=aUV;vFade=aStyle.y;
  vFog=clamp((distance(uCam,world)-uFogNear)*uFogDensity,0.0,1.0);
  gl_Position=uVP*vec4(world,1.0);
}`;
  const fragment=`precision mediump float;
uniform sampler2D uTexture;
uniform float uHasTexture;
uniform vec3 uColor;
uniform vec3 uFogColor;
varying vec2 vUV;
varying vec3 vLight;
varying float vFog;
varying float vFade;
void main(){
  vec4 tex=uHasTexture>0.5?texture2D(uTexture,vUV):vec4(1.0);
  if(tex.a<0.5) discard;
  // Screen-door transparency preserves the same tree mesh when the camera is obstructed.
  if(vFade<0.99){
    float pattern=mod(floor(gl_FragCoord.x)+2.0*floor(gl_FragCoord.y),4.0)/4.0;
    if(pattern>=vFade) discard;
  }
  gl_FragColor=vec4(mix(tex.rgb*uColor*vLight,uFogColor,vFog),1.0);
}`;
  function compile(type,src){
    const shader=gl.createShader(type);gl.shaderSource(shader,src);gl.compileShader(shader);
    if(!gl.getShaderParameter(shader,gl.COMPILE_STATUS)){
      console.warn('[Models] shader',gl.getShaderInfoLog(shader));gl.deleteShader(shader);return null;
    }
    return shader;
  }
  function init(context){
    if(!context||!source().meshes||!Object.keys(source().meshes).length)return false;
    if(gl===context&&(program||initFailed))return !!program;
    gl=context;program=null;initFailed=false;cache.clear();textures.clear();groups.clear();
    const vs=compile(gl.VERTEX_SHADER,vertex),fs=compile(gl.FRAGMENT_SHADER,fragment);
    if(!vs||!fs){initFailed=true;return false;}
    const prog=gl.createProgram();gl.attachShader(prog,vs);gl.attachShader(prog,fs);
    gl.linkProgram(prog);gl.deleteShader(vs);gl.deleteShader(fs);
    if(!gl.getProgramParameter(prog,gl.LINK_STATUS)){
      console.warn('[Models] link',gl.getProgramInfoLog(prog));gl.deleteProgram(prog);initFailed=true;return false;
    }
    program=prog;instanceBuffer=gl.createBuffer();
    for(const name of ['aPosition','aNormal','aUV','aTransform','aStyle','aJoint','aWeight','uSkin','uBones[0]','uVP','uTime','uAnimate','uImpostor','uCam','uAmbient','uSun','uSunDir','uLightPos','uLightPower','uLightCount','uFogNear','uFogDensity','uTexture','uHasTexture','uColor','uFogColor']){
      loc[name]=name[0]==='a'?gl.getAttribLocation(prog,name):gl.getUniformLocation(prog,name);
    }
    stats.assets=Object.keys(source().meshes).length;
    // Start decoding every packaged texture at startup, before a mesh is queued.
    for(const model of [...Object.values(source().meshes),...Object.values(external().lods||{})])
      for(const part of model.parts||[])if(part.tex)imageTexture(part.tex);
    return true;
  }
  function resolve(category,type){
    const map=source().modelMap||{};return map[category+':'+type]||map[category+':default']||null;
  }
  function has(category,type){const id=resolve(category,type);return !!(id&&source().meshes&&source().meshes[id]);}
  function imageTexture(url){
    if(!url)return null;
    let result=textures.get(url);if(result)return result;
    const context=gl;
    result={ready:false,failed:false,texture:gl.createTexture()};textures.set(url,result);
    const img=new Image();
    img.onload=()=>{
      if(gl!==context||!result.texture)return;
      try{
        gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,result.texture);
        gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
        gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img);
        const pot=n=>n>0&&(n&(n-1))===0;
        if(pot(img.width)&&pot(img.height)){gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);}
        else gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
        const error=gl.getError();if(error!==gl.NO_ERROR)throw Error('WebGL error '+error);
        result.ready=true;
      }catch(error){result.failed=true;console.warn('[Models] texture upload',url,error);}
    };
    img.onerror=()=>{result.failed=true;console.warn('[Models] missing texture',url);};
    // Embedded image data is compatible with direct index.html/file:// launch.
    img.src=(external().textures||{})[url]||url;
    return result;
  }
  function buffers(key,model){
    if(cache.has(key))return cache.get(key);
    const parts=[];
    for(const item of model.parts||[]){
      let floats;
      if(typeof item.q==='string'){
        const b=atob(item.q);if(b.length<36||b.length%36!==0||b.length>2000000){cache.set(key,[]);return [];}
        const bytes=new Uint8Array(b.length);for(let i=0;i<b.length;i++)bytes[i]=b.charCodeAt(i);
        const q=new Int16Array(bytes.buffer);floats=new Float32Array(q.length/6*8);
        for(let i=0,j=0;i<q.length;i+=6,j+=8){floats[j]=q[i]/8192;floats[j+1]=q[i+1]/8192;floats[j+2]=q[i+2]/8192;floats[j+3]=q[i+3]/32767;floats[j+4]=q[i+4]/32767;floats[j+5]=q[i+5]/32767;}
      }else{if(!Array.isArray(item.v)||item.v.length<24||item.v.length%24!==0||item.v.length>250000){cache.set(key,[]);return [];}floats=new Float32Array(item.v);}
      if(!floats.every(Number.isFinite)){cache.set(key,[]);return [];}
      const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,floats,gl.STATIC_DRAW);
      parts.push({buffer:b,length:floats.length/8,color:item.color||[1,1,1],tex:item.tex||null});
    }
    cache.set(key,parts);return parts;
  }
  function readyParts(key,model){
    const parts=buffers(key,model);if(!parts.length){stats.failed++;return null;}
    for(const part of parts)if(part.tex){
      const t=imageTexture(part.tex);if(!t.ready){if(t.failed)stats.failed++;else stats.pending++;return null;}
    }
    return parts;
  }
  function push(category,type,x,y,z,scale,yaw,options={}){
    const id=resolve(category,type);if(!program||!id||!has(category,type))return false;
    const dedup=category+':'+type+':'+x.toFixed(3)+':'+y.toFixed(3)+':'+z.toFixed(3);
    if(seen.has(dedup))return true;
    const full=source().meshes[id],low=(external().lods||{})[id];
    let model=options.low&&low?low:full,key=model===low?id+':lod':id;
    const anim=(window.V10CreatureClips||{})[id];
    if(anim&&options.clip){const clip=anim[options.clip]||anim.idle||anim.flying;if(clip){const t=Math.max(0,options.clock||0),phase=options.once?Math.min(.9999,t/clip.duration):t/clip.duration%1;const frame=Math.floor(phase*clip.frames.length);model=clip.frames[frame];key=id+':frame:'+Object.keys(anim).find(k=>anim[k]===clip)+':'+frame;}}
    let parts=readyParts(key,model);
    // Keep the imported silhouette if either level is ready; never draw a white untextured mesh.
    if(!parts&&low){model=model===low?full:low;key=model===low?id+':lod':id;parts=readyParts(key,model);}
    if(!parts)return false;
    let group=groups.get(key);if(!group){group={parts,model,instances:[]};groups.set(key,group);}
    group.instances.push(x,y,z,scale||1,yaw||0,options.fade===undefined?1:options.fade);
    seen.add(dedup);stats.models++;if(model===low)stats.lod++;
    return true;
  }
  function pushAnimated(variant,animation,x,y,z,scale,yaw){
    if(!program||!animation||!window.PlayerAnimation)return false;
    const key='animated-player:'+variant,model=animation.model;
    let parts=cache.get(key);
    if(!parts){parts=[];for(const item of model.parts){const v=PlayerAnimation.floats(item.v);if(v.length!==item.count*16||!v.every(Number.isFinite))return false;const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,v,gl.STATIC_DRAW);parts.push({buffer,length:item.count,color:item.color,tex:item.tex||null});}cache.set(key,parts);}
    for(const part of parts)if(part.tex)imageTexture(part.tex);
    groups.set(key,{parts,model:{},pose:animation.pose,instances:[x,y,z,scale,yaw,1]});stats.models++;return true;
  }
  function startFrame(context){
    groups.clear();seen.clear();
    // Keep only a bounded set of baked animation frames resident on the GPU.
    const frameKeys=[...cache.keys()].filter(k=>k.includes(':frame:'));for(const k of frameKeys.slice(0,Math.max(0,frameKeys.length-100))){for(const p of cache.get(k)||[])gl.deleteBuffer(p.buffer);cache.delete(k);}
    for(const k of ['models','draws','lod','pending','failed','triangles'])stats[k]=0;
    if(context)init(context);
  }
  function draw(context,vp,eye,fogColor,inst,time,palette,lighting={}){
    if(!groups.size||!inst||!init(context))return;
    gl.useProgram(program);gl.enable(gl.DEPTH_TEST);gl.disable(gl.BLEND);gl.disable(gl.CULL_FACE);gl.depthMask(true);
    const maxAttrs=gl.getParameter(gl.MAX_VERTEX_ATTRIBS);
    // The voxel engine leaves instanced attributes enabled; do not inherit their buffers/divisors.
    for(let i=0;i<maxAttrs;i++){gl.disableVertexAttribArray(i);inst.vertexAttribDivisorANGLE(i,0);}
    try{
      gl.uniformMatrix4fv(loc.uVP,false,vp);gl.uniform3fv(loc.uCam,eye);
      gl.uniform3fv(loc.uAmbient,palette?palette.ambient:[.53,.53,.53]);
      gl.uniform3fv(loc.uSun,palette?palette.sun:[.47,.47,.47]);
      gl.uniform3fv(loc.uSunDir,palette?palette.sunDir:[.35,.84,.39]);
      gl.uniform3fv(loc.uFogColor,fogColor);gl.uniform1f(loc.uTime,time);
      gl.uniform3fv(loc.uLightPos,lighting.pos||new Float32Array(18));
      gl.uniform1fv(loc.uLightPower,lighting.power||new Float32Array(6));
      gl.uniform1f(loc.uLightCount,lighting.count||0);gl.uniform1f(loc.uFogNear,lighting.fogNear??18);gl.uniform1f(loc.uFogDensity,lighting.fogDensity??.025);
      gl.activeTexture(gl.TEXTURE0);gl.uniform1i(loc.uTexture,0);
      function attrib(name,size,stride,offset,divisor){
        const a=loc[name];if(a<0)return;gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,size,gl.FLOAT,false,stride,offset);inst.vertexAttribDivisorANGLE(a,divisor);
      }
      for(const group of groups.values()){
        const count=group.instances.length/6;
        gl.bindBuffer(gl.ARRAY_BUFFER,instanceBuffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(group.instances),gl.DYNAMIC_DRAW);
        attrib('aTransform',4,24,0,1);attrib('aStyle',2,24,16,1);
        gl.uniform1f(loc.uSkin,group.pose?1:0);if(group.pose)gl.uniform4fv(loc['uBones[0]'],group.pose);
        gl.uniform1f(loc.uAnimate,group.model.anim==='procedural'?1:0);gl.uniform1f(loc.uImpostor,group.model.impostor?1:0);
        for(const part of group.parts){
          gl.bindBuffer(gl.ARRAY_BUFFER,part.buffer);
          const stride=group.pose?64:32;attrib('aPosition',3,stride,0,0);attrib('aNormal',3,stride,12,0);attrib('aUV',2,stride,24,0);
          if(group.pose){attrib('aJoint',4,64,32,0);attrib('aWeight',4,64,48,0);}else{for(const a of [loc.aJoint,loc.aWeight])if(a>=0){gl.disableVertexAttribArray(a);inst.vertexAttribDivisorANGLE(a,0);}}
          const tex=part.tex?textures.get(part.tex):null;const ready=!!(tex&&tex.ready);
          if(part.tex&&!ready&&!group.pose)continue;
          gl.uniform3fv(loc.uColor,part.tex&&!ready?[.48,.36,.25]:part.color);
          gl.uniform1f(loc.uHasTexture,ready?1:0);if(ready)gl.bindTexture(gl.TEXTURE_2D,tex.texture);
          inst.drawArraysInstancedANGLE(gl.TRIANGLES,0,part.length,count);
          stats.draws++;stats.triangles+=part.length/3*count;
        }
      }
    }finally{
      for(let i=0;i<maxAttrs;i++){gl.disableVertexAttribArray(i);inst.vertexAttribDivisorANGLE(i,0);}
      gl.enable(gl.CULL_FACE);groups.clear();
    }
  }
  window.KenneyMeshRenderer={init,has,push,pushAnimated,startFrame,draw,stats};
})();
