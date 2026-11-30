'use strict';
/* Optional offline Kenney mesh renderer. Static GLB meshes converted by tools/install-kenney.py.
   Falls back to the native block models when no compatible assets are installed. */
(function(){
  const source=()=>window.KenneyAssets||{};
  let gl=null,program=null,loc={},cache=new Map(),textures=new Map(),queue=[];
  const stats={models:0,draws:0,assets:0};
  const vertex=`attribute vec3 aPosition;
attribute vec3 aNormal;
attribute vec2 aUV;
uniform mat4 uVP;
uniform vec3 uPosition;
uniform float uScale;
uniform float uYaw;
uniform float uTime;
uniform float uAnimate;
uniform vec3 uCam;
uniform vec3 uAmbient;
uniform vec3 uSun;
uniform vec3 uSunDir;
varying vec2 vUV;
varying vec3 vLight;
varying float vFog;
void main(){
  vec3 pos=aPosition;
  // Lightweight idle/movement animation for imported non-skinned meshes.
  if(uAnimate>0.5){
    float phase=sin(uTime*3.3+uPosition.x*0.41+uPosition.z*0.52);
    pos.x+=phase*0.025*clamp(2.0-pos.y,0.0,1.0);
    pos.y+=abs(phase)*0.014;
  }
  float c=cos(uYaw),s=sin(uYaw);
  vec3 world=uPosition + uScale*vec3(pos.x*c-pos.z*s,pos.y,pos.x*s+pos.z*c);
  vec3 n=normalize(vec3(aNormal.x*c-aNormal.z*s,aNormal.y,aNormal.x*s+aNormal.z*c));
  vLight=uAmbient+max(0.0,dot(n,uSunDir))*uSun;
  vUV=aUV;
  vFog=clamp((distance(uCam,world)-18.0)/40.0,0.0,0.8);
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
void main(){
  vec4 tex=uHasTexture>0.5?texture2D(uTexture,vUV):vec4(1.0);
  if(tex.a<0.2) discard;
  gl_FragColor=vec4(mix(tex.rgb*uColor*vLight,uFogColor,vFog),tex.a);
}`;
  function compile(type,source){
    const shader=gl.createShader(type);
    gl.shaderSource(shader,source);gl.compileShader(shader);
    if(!gl.getShaderParameter(shader,gl.COMPILE_STATUS)){
      console.warn('[Kenney] mesh shader',gl.getShaderInfoLog(shader));gl.deleteShader(shader);return null;
    }
    return shader;
  }
  function init(context){
    if(!context || !source().meshes || !Object.keys(source().meshes).length)return false;
    if(gl===context && program)return true;
    gl=context;cache.clear();textures.clear();
    const vs=compile(gl.VERTEX_SHADER,vertex),fs=compile(gl.FRAGMENT_SHADER,fragment);
    if(!vs||!fs)return false;
    const prog=gl.createProgram();gl.attachShader(prog,vs);gl.attachShader(prog,fs);
    gl.linkProgram(prog);gl.deleteShader(vs);gl.deleteShader(fs);
    if(!gl.getProgramParameter(prog,gl.LINK_STATUS)){
      console.warn('[Kenney] mesh link',gl.getProgramInfoLog(prog));return false;
    }
    program=prog;
    for(const name of ['aPosition','aNormal','aUV','uVP','uPosition','uScale','uYaw','uTime','uAnimate','uCam','uAmbient','uSun','uSunDir','uTexture','uHasTexture','uColor','uFogColor']){
      loc[name]=name[0]==='a'?gl.getAttribLocation(prog,name):gl.getUniformLocation(prog,name);
    }
    stats.assets=Object.keys(source().meshes).length;
    return true;
  }
  function resolve(category,type){
    const map=source().modelMap||{};
    return map[category+':'+type]||map[category+':default']||null;
  }
  function has(category,type){
    const id=resolve(category,type);
    return !!(id && source().meshes && source().meshes[id]);
  }
  function push(category,type,x,y,z,scale,yaw){
    const id=resolve(category,type);
    if(!id || !has(category,type))return false;
    if(queue.length>=100)return false;
    queue.push({id,x,y,z,scale:scale||1,yaw:yaw||0});return true;
  }
  function startFrame(){queue.length=0;stats.models=0;stats.draws=0;}
  function imageTexture(url){
    if(!url)return null;
    let result=textures.get(url);
    if(result)return result;
    result={ready:false,texture:gl.createTexture()};textures.set(url,result);
    const img=new Image();
    img.onload=()=>{
      if(!gl||!result.texture)return;
      try{
        gl.bindTexture(gl.TEXTURE_2D,result.texture);
        gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);
        gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
        result.ready=true;
      }catch(error){console.warn('[Kenney] texture upload',url,error);}
    };
    img.onerror=()=>console.warn('[Kenney] missing texture',url);
    img.src=url;
    return result;
  }
  function buffers(id){
    if(cache.has(id))return cache.get(id);
    const model=source().meshes[id];
    if(!model)return [];
    const parts=[];
    for(const item of model.parts||[]){
      if(!Array.isArray(item.v)||item.v.length<24||item.v.length%8!==0)continue;
      // Per-vertex: [position.xyz, normal.xyz, texcoord.xy]
      if(item.v.length>250000)continue;
      const floats=new Float32Array(item.v);
      if(!floats.every(Number.isFinite))continue;
      const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);
      gl.bufferData(gl.ARRAY_BUFFER,floats,gl.STATIC_DRAW);
      parts.push({buffer:b,length:floats.length/8,color:item.color||[1,1,1],tex:item.tex||null});
    }
    cache.set(id,parts);return parts;
  }
  function draw(context,vp,eye,fogColor,inst,time,palette){
    if(!queue.length || !init(context))return;
    const commands=queue;gl.useProgram(program);
    gl.enable(gl.DEPTH_TEST);gl.disable(gl.BLEND);gl.disable(gl.CULL_FACE);gl.depthMask(true);
    gl.uniformMatrix4fv(loc.uVP,false,vp);
    gl.uniform3fv(loc.uCam,eye);
    gl.uniform3fv(loc.uAmbient,palette?palette.ambient:[.53,.53,.53]);
    gl.uniform3fv(loc.uSun,palette?palette.sun:[.47,.47,.47]);
    gl.uniform3fv(loc.uSunDir,palette?palette.sunDir:[.35,.84,.39]);
    gl.uniform3fv(loc.uFogColor,fogColor);
    gl.uniform1f(loc.uTime,time);
    gl.activeTexture(gl.TEXTURE0);gl.uniform1i(loc.uTexture,0);
    for(const obj of commands){
      const parts=buffers(obj.id);if(!parts.length)continue;
      gl.uniform3f(loc.uPosition,obj.x,obj.y,obj.z);
      gl.uniform1f(loc.uScale,obj.scale);
      gl.uniform1f(loc.uYaw,obj.yaw);
      gl.uniform1f(loc.uAnimate,source().meshes[obj.id].anim==='procedural'?1:0);
      for(const part of parts){
        gl.bindBuffer(gl.ARRAY_BUFFER,part.buffer);
        for(const [n,size,offset] of [['aPosition',3,0],['aNormal',3,12],['aUV',2,24]]){
          const a=loc[n];if(a<0)continue;
          gl.enableVertexAttribArray(a);
          gl.vertexAttribPointer(a,size,gl.FLOAT,false,32,offset);
          if(inst)inst.vertexAttribDivisorANGLE(a,0);
        }
        gl.uniform3fv(loc.uColor,part.color);
        const tex=imageTexture(part.tex);
        gl.uniform1f(loc.uHasTexture,tex&&tex.ready?1:0);
        if(tex&&tex.ready)gl.bindTexture(gl.TEXTURE_2D,tex.texture);
        gl.drawArrays(gl.TRIANGLES,0,part.length);
        stats.draws++;
      }
      stats.models++;
    }
    gl.enable(gl.CULL_FACE);queue=[];
  }
  window.KenneyMeshRenderer={init,has,push,startFrame,draw,stats};
})();
