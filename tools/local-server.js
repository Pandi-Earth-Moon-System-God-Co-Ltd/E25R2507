'use strict';
/* 本地 HTTP 静态服务：避免某些浏览器策略把 file:// 拦为 chrome-error:// 页面。 */
const fs=require('fs');
const http=require('http');
const path=require('path');

function startStaticServer(root){
  const base=path.resolve(root);
  const mime={'.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8',
    '.html':'text/html; charset=utf-8','.json':'application/json; charset=utf-8',
    '.png':'image/png','.jpg':'image/jpeg','.svg':'image/svg+xml','.webp':'image/webp'};
  const server=http.createServer((request,response)=>{
    let pathname;
    try{pathname=decodeURIComponent(new URL(request.url,'http://127.0.0.1').pathname);}catch(e){response.writeHead(400).end('Bad Request');return;}
    const file=path.resolve(base,'.'+pathname);
    if(file!==base&&!file.startsWith(base+path.sep)){response.writeHead(403).end('Forbidden');return;}
    fs.stat(file,(err,stat)=>{
      if(err||!stat.isFile()){response.writeHead(404).end('Not Found');return;}
      response.setHeader('Content-Type',mime[path.extname(file)]||'application/octet-stream');
      response.setHeader('Cache-Control','no-store');
      fs.createReadStream(file).on('error',()=>response.destroy()).pipe(response);
    });
  });
  return new Promise((resolve,reject)=>{
    server.once('error',reject);
    server.listen(0,'127.0.0.1',()=>{
      server.off('error',reject);
      const address=server.address();
      resolve({server,url:'http://127.0.0.1:'+address.port+'/game.html'});
    });
  });
}
module.exports={startStaticServer};
