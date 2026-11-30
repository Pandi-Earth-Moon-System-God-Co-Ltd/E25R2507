#!/usr/bin/env python3
"""Download CC0 Kenney packs and build offline Pixel Survival asset manifest.
Python 3.10+ stdlib only. Run from any working directory.
"""
from __future__ import annotations
import argparse, base64, hashlib, json, math, re, struct, sys, zipfile
from collections import defaultdict
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urljoin, urlparse
from html import unescape

ROOT=Path(__file__).resolve().parents[1]
CACHE=ROOT/'assets'/'kenney'/'source-zips'
OUT=ROOT/'assets'/'kenney'
PACKS={
 'rpg-audio':('audio','https://kenney.nl/assets/rpg-audio'),
 'impact-sounds':('audio','https://kenney.nl/assets/impact-sounds'),
 'interface-sounds':('audio','https://kenney.nl/assets/interface-sounds'),
 'sci-fi-sounds':('audio','https://kenney.nl/assets/sci-fi-sounds'),
 'blocky-characters':('model','https://kenney.nl/assets/blocky-characters'),
 'factory-kit':('model','https://kenney.nl/assets/factory-kit'),
 'fantasy-town-kit':('model','https://kenney.nl/assets/fantasy-town-kit'),
 'mini-dungeon':('model','https://kenney.nl/assets/mini-dungeon'),
}
# Ordered patterns select existing real files; no invented filenames or synthetic replacements.
EVENTS={
 'step':['footstep','step','walk'], 'mine':['impactstone','stone','impactmetal','impact'],
 'chop':['impactwood','wood','hit'], 'build':['impactwood','drop','impact'],
 'attack':['weapon','sword','swish','swing','impact'], 'hurt':['hurt','damage','impact'],
 'collect':['coin','pickup','collect','confirmation'], 'craft':['confirmation','book','click'],
 'machineOpen':['open','click','switch','confirmation'],
 'machine':['machine','engine','motor','metal','switch'],
 'cave':['door','open','low'], 'caveOut':['door','open','confirmation'],
 'eat':['eat','bite','food'], 'drink':['drink','water'],
 'uiClick':['click','switch','select'], 'uiConfirm':['confirmation','accept','positive'],
 'uiError':['error','negative','deny'],
}
KEYWORDS={
 'machine':{'crusher':['crusher','grinder','machine','engine'],
            'steamBoiler':['boiler','tank','furnace','machine'],
            'assembler':['assembler','robot','machine'],
            'solarPanel':['solar','panel','machine'],
            'batteryBuffer':['battery','power','machine'],
            'default':['machine','generator','engine','control','console','furnace']},
 'belt':{'default':['conveyor','belt']},
 'house':{'default':['house','home','building','shop']},
 'ruin':{'default':['ruin','pillar','stone','wall']},
 'villager':{'default':['villager','worker','trader','farmer','human','character']},
 'enemy':{'zombie':['zombie','undead'],'skeleton':['skeleton'],'creeper':['creeper']},
}
UA='PixelSurvival-KenneyInstaller/1.0 (+https://kenney.nl/)'

def download(slug,url):
    CACHE.mkdir(parents=True,exist_ok=True)
    destination=CACHE/(slug+'.zip')
    if destination.exists() and zipfile.is_zipfile(destination):
        return destination
    print('Checking official Kenney page:',url,flush=True)
    request=Request(url,headers={'User-Agent':UA})
    with urlopen(request,timeout=35) as response:
        page=response.read(2_000_000).decode('utf-8','replace')
    # Official pages carry direct media zip URLs in hrefs. Refuse redirects to a different host.
    links=re.findall(r'''(?:href|data-url)\s*=\s*["']([^"']+\.zip(?:\?[^"']*)?)["']''',page,re.I)
    links += re.findall(r'''https://kenney\.nl/media/pages/assets/[^\s"']+?\.zip''',page,re.I)
    links=[unescape(x.replace('\\/','/')) for x in links]
    urls=[urljoin(url,link) for link in links]
    urls=[u for u in urls if urlparse(u).hostname in ('kenney.nl','www.kenney.nl') and '/media/' in urlparse(u).path]
    if not urls:
        raise RuntimeError('Official ZIP link not found; please save the download as '+str(destination))
    actual=urls[0]
    tmp=destination.with_suffix('.part')
    try:
        with urlopen(Request(actual,headers={'User-Agent':UA}),timeout=90) as response,open(tmp,'wb') as stream:
            if urlparse(response.url).hostname not in ('kenney.nl','www.kenney.nl'):
                raise RuntimeError('Unexpected third-party download redirect')
            n=0
            while True:
                chunk=response.read(1024*512)
                if not chunk:break
                n+=len(chunk)
                if n>70_000_000:raise RuntimeError('Archive exceeds 70 MB safety cap')
                stream.write(chunk)
        if not zipfile.is_zipfile(tmp):raise RuntimeError('Downloaded file not ZIP')
        tmp.replace(destination)
        print('Downloaded',slug,n,'bytes',flush=True)
        return destination
    finally:
        tmp.unlink(missing_ok=True)

def safe_entries(z):
    for info in z.infolist():
        p=Path(info.filename.replace('\\','/'))
        if info.is_dir() or p.is_absolute() or '..' in p.parts or info.file_size>12_000_000:continue
        yield info

def extract_sounds(pack,path):
    out=[]
    with zipfile.ZipFile(path) as z:
        for info in safe_entries(z):
            ext=Path(info.filename).suffix.lower()
            if ext not in ('.ogg','.wav','.mp3'):continue
            basename=Path(info.filename).stem
            if info.file_size>1_800_000:continue
            src=z.read(info)
            filename=(pack+'_'+re.sub(r'[^a-zA-Z0-9_-]','_',basename)+ext).lower()
            location=OUT/'audio'/filename
            location.parent.mkdir(parents=True,exist_ok=True)
            location.write_bytes(src)
            out.append({'name':basename.lower(),'pack':pack,'url':'assets/kenney/audio/'+filename,'size':len(src)})
    return out

def create_audio_map(sounds):
    result={}
    for event,terms in EVENTS.items():
        ranking=[]
        for sound in sounds:
            name=re.sub('[^a-z0-9]+','',sound['name'])
            for rank,term in enumerate(terms):
                if term in name:
                    bonus=40 if event.startswith('ui') and sound['pack']=='interface-sounds' else 0
                    bonus+=30 if event=='step' and sound['pack']=='rpg-audio' else 0
                    # Avoid too many repetitions and keep short effects snappy
                    ranking.append((rank*100-bonus+sound['size']/400_000,sound['url']))
                    break
        ranking.sort(key=lambda r:r[0])
        if ranking: result[event]=list(dict.fromkeys(u for _,u in ranking[:5]))
    return result

# Small dependency-free glTF2 GLB reader; statically triangulates meshes for legacy WebGL1.
COMPONENTS={5120:('b',1),5121:('B',1),5122:('h',2),5123:('H',2),5125:('I',4),5126:('f',4)}
COUNTS={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def read_glb(src):
    if src[:4]!=b'glTF' or len(src)<20:return None
    magic,version,total=struct.unpack_from('<4sII',src)
    if version!=2 or total>len(src):return None
    off=12;chunks=[]
    while off+8<=total:
        n,t=struct.unpack_from('<I4s',src,off);off+=8
        chunks.append((t,src[off:off+n]));off+=n
    doc=next((json.loads(c.decode('utf-8')) for t,c in chunks if t==b'JSON'),None)
    binary=next((c for t,c in chunks if t==b'BIN\0'),None)
    return (doc,binary) if doc and binary else None

def accessor(doc,binary,index):
    acc=doc['accessors'][index]; view=doc['bufferViews'][acc['bufferView']]
    typ,size=COMPONENTS[acc['componentType']]
    dim=COUNTS[acc['type']]
    stride=view.get('byteStride',size*dim)
    start=view.get('byteOffset',0)+acc.get('byteOffset',0)
    if acc['count']>200000 or stride*acc['count']>15_000_000:raise ValueError('GLB too large')
    return [struct.unpack_from('<'+typ*dim,binary,start+i*stride) for i in range(acc['count'])]

def mat_mul(a,b):
    return [sum(a[k*4+r]*b[c*4+k] for k in range(4)) for c in range(4) for r in range(4)]
I=[1.,0,0,0,0,1.,0,0,0,0,1.,0,0,0,0,1.]
def node_matrix(node):
    if 'matrix' in node:return node['matrix']
    x,y,z,w=node.get('rotation',[0,0,0,1]); t=node.get('translation',[0,0,0]); s=node.get('scale',[1,1,1])
    m=[1-2*(y*y+z*z),2*(x*y+z*w),2*(x*z-y*w),0,
       2*(x*y-z*w),1-2*(x*x+z*z),2*(y*z+x*w),0,
       2*(x*z+y*w),2*(y*z-x*w),1-2*(x*x+y*y),0,t[0],t[1],t[2],1]
    for c in range(3):
        for r in range(3):m[c*4+r]*=s[c]
    return m

def tx(m,v):return (m[0]*v[0]+m[4]*v[1]+m[8]*v[2]+m[12],m[1]*v[0]+m[5]*v[1]+m[9]*v[2]+m[13],m[2]*v[0]+m[6]*v[1]+m[10]*v[2]+m[14])
def normal(a,b,c):
    u=[b[i]-a[i] for i in range(3)];v=[c[i]-a[i] for i in range(3)]
    n=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);l=math.sqrt(sum(q*q for q in n)) or 1
    return [q/l for q in n]

def extract_model_from_glb(path,info,name,category):
    with zipfile.ZipFile(path) as z: raw=z.read(info)
    parsed=read_glb(raw)
    if not parsed:return None
    doc,binary=parsed
    nodes=doc.get('nodes',[])
    roots=(doc.get('scenes',[{}])[doc.get('scene',0)]).get('nodes',list(range(len(nodes))))
    data=[]; visits=set()
    def walk(i,parent):
        if i in visits or i>=len(nodes):return
        visits.add(i);node=nodes[i];mat=mat_mul(parent,node_matrix(node))
        if 'mesh' in node:
            for prim in doc['meshes'][node['mesh']].get('primitives',[]):
                if prim.get('mode',4)!=4 or 'POSITION' not in prim.get('attributes',{}):continue
                try:
                    pos=accessor(doc,binary,prim['attributes']['POSITION'])
                    uv=accessor(doc,binary,prim['attributes']['TEXCOORD_0']) if 'TEXCOORD_0' in prim['attributes'] else [(0.,0.)]*len(pos)
                    inds=[r[0] for r in accessor(doc,binary,prim['indices'])] if 'indices' in prim else list(range(len(pos)))
                except (KeyError,ValueError,struct.error,IndexError):continue
                if len(inds)>90_000:continue
                matIndex=prim.get('material',0)
                matDef=(doc.get('materials') or [{}])[min(matIndex,len(doc.get('materials') or [{}])-1)]
                pbr=matDef.get('pbrMetallicRoughness',{})
                color=pbr.get('baseColorFactor',[1,1,1,1])[:3]
                tex=None
                entry=pbr.get('baseColorTexture')
                if entry:
                    try:
                        td=doc['textures'][entry['index']];img=doc['images'][td['source']]
                        bv=doc['bufferViews'][img['bufferView']];st=bv.get('byteOffset',0);ed=st+bv['byteLength'];blob=binary[st:ed]
                        if len(blob)<3_000_000:
                            ext='.png' if blob[:8]==b'\x89PNG\r\n\x1a\n' else '.jpg' if blob[:2]==b'\xff\xd8' else None
                            if ext:
                                digest=hashlib.sha256(blob).hexdigest()[:12];fileName=digest+ext
                                loc=OUT/'textures'/fileName;loc.parent.mkdir(parents=True,exist_ok=True);loc.write_bytes(blob)
                                tex='assets/kenney/textures/'+fileName
                    except (IndexError,KeyError):pass
                verts=[]
                for k in range(0,len(inds)-2,3):
                    ia,ib,ic=inds[k:k+3]
                    if max(ia,ib,ic)>=len(pos):continue
                    tri=[tx(mat,pos[j]) for j in (ia,ib,ic)]
                    nn=normal(*tri)
                    for j,p in zip((ia,ib,ic),tri):
                        t=uv[j] if j<len(uv) else (0,0)
                        verts.extend((p[0],p[1],p[2],*nn,t[0],t[1]))
                if verts:data.append({'v':verts,'color':color,'tex':tex})
        for child in node.get('children',[]):walk(child,mat)
    for root in roots:walk(root,I)
    if not data:return None
    vals=[p for part in data for p in part['v']]
    for a in vals:
        if not math.isfinite(a):return None
    xx=vals[0::8]; yy=vals[1::8]; zz=vals[2::8]
    dx=max(xx)-min(xx);dy=max(yy)-min(yy);dz=max(zz)-min(zz)
    if max(dx,dy,dz)<1e-5:return None
    # Normalize to a single tile; houses are resized by the runtime placement scale.
    factor=1.0/max(dx,dz,dy/1.6,0.0001)
    midx=(min(xx)+max(xx))/2;midz=(min(zz)+max(zz))/2;low=min(yy)
    for part in data:
        v=part['v']
        for i in range(0,len(v),8):
            v[i]=round((v[i]-midx)*factor,4);v[i+1]=round((v[i+1]-low)*factor,4);v[i+2]=round((v[i+2]-midz)*factor,4)
            for j in (3,4,5,6,7):v[i+j]=round(v[i+j],4)
        if len(v)>100_000:part['v']=v[:(100_000//24)*24]
    return {'name':name,'category':category,'parts':data,'anim':'procedural' if category in ('enemy','villager') else 'none'}

def group_for_model(pack,stem):
    s=stem.lower()
    if pack=='factory-kit':return 'belt' if 'conveyor' in s or 'belt' in s else 'machine'
    if pack=='fantasy-town-kit':return 'house'
    if pack=='mini-dungeon':return 'ruin'
    if pack=='blocky-characters':
        if 'zombie' in s or 'skeleton' in s or 'creeper' in s:return 'enemy'
        return 'villager'
    return None

def extract_models(pack,path,model_limit=12):
    modelList=[]
    with zipfile.ZipFile(path) as z:
        infos=[info for info in safe_entries(z) if info.filename.lower().endswith('.glb') and info.file_size<7_000_000]
        # Prefer useful names and keep total size bounded, avoiding 140 full meshes on integrated graphics.
        words= sum((v for d in KEYWORDS.values() for v in d.values()),[])
        infos.sort(key=lambda i:(0 if any(w in i.filename.lower() for w in words) else 1,i.file_size))
        for info in infos:
            if len(modelList)>=model_limit:break
            stem=Path(info.filename).stem
            category=group_for_model(pack,stem)
            if not category:continue
            try: model=extract_model_from_glb(path,info,stem,category)
            except (Exception) as ex:
                print('Skip incompatible GLB',info.filename,ex)
                continue
            if model:
                model['id']=pack+':'+re.sub('[^a-z0-9-]','-',stem.lower())
                modelList.append(model)
    return modelList

def choose_models(models):
    group=defaultdict(list)
    for model in models:group[model['category']].append(model)
    chosen={}
    for category,items in KEYWORDS.items():
        for subtype,terms in items.items():
            candidates=group[category]
            matches=sorted((m for m in candidates if any(w in m['name'].lower() for w in terms)),key=lambda m:min((m['name'].lower().find(w) for w in terms if w in m['name'].lower()),default=99))
            if matches:chosen[category+':'+subtype]=matches[0]['id']
            elif category=='villager' and subtype=='default' and candidates:chosen[category+':default']=candidates[0]['id']
    return chosen

def write_js(audio,models,selected,packs):
    OUT.mkdir(parents=True,exist_ok=True)
    # Preserve previous content only when already sourced through this installer.
    objectData={'audio':audio,'meshes':{m['id']:{k:v for k,v in m.items() if k!='id'} for m in models},'modelMap':selected,'installedPacks':packs}
    target=OUT/'manifest.js'
    target.write_text('/* Automatically built from official Kenney CC0 archives. */\nwindow.KenneyAssets = '+json.dumps(objectData,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
    return target

def main():
    parser=argparse.ArgumentParser(description='Install selected Kenney CC0 assets into Pixel Survival')
    parser.add_argument('--packs',choices=('audio','all','models'),default='all',help='audio=4 sound packs; models=4 model packs; all=both')
    parser.add_argument('--offline',action='store_true',help='Use ZIPs already in assets/kenney/source-zips (no network)')
    args=parser.parse_args()
    selectedPacks=[k for k,(kind,_) in PACKS.items() if args.packs=='all' or args.packs==kind+'s' or args.packs==kind]
    audioFiles=[];models=[];good=[]
    # When updating one category, preserve previously installed data from a machine-readable meta file.
    meta=OUT/'metadata.json'
    try:old=json.loads(meta.read_text('utf-8'))
    except (OSError,ValueError):old={}
    if args.packs=='models':audioFiles=old.get('audioFiles',[])
    if args.packs=='audio':models=old.get('models',[])
    for slug in selectedPacks:
        kind,url=PACKS[slug]
        try:
            location=CACHE/(slug+'.zip') if args.offline else download(slug,url)
            if not zipfile.is_zipfile(location):raise RuntimeError('Missing ZIP: '+str(location))
            if kind=='audio':audioFiles += extract_sounds(slug,location)
            else:models += extract_models(slug,location, 12 if slug=='factory-kit' else 5)
            good.append(slug)
        except Exception as error:
            print('[WARNING]',slug,error,file=sys.stderr)
    installed=sorted(set(good+old.get('installedPacks',[])))
    mapping=choose_models(models)
    soundMapping=create_audio_map(audioFiles)
    path=write_js(soundMapping,models,mapping,installed)
    meta.write_text(json.dumps({'audioFiles':audioFiles,'models':models,'installedPacks':installed},ensure_ascii=False),encoding='utf-8')
    print('Kenney installed: packs=',len(good),'audio=',len(audioFiles),'meshes=',len(models),'events=',len(soundMapping))
    print('Generated:',path.relative_to(ROOT))
    if not good:
        print('No new downloads installed. Existing game fallback is still functional.',file=sys.stderr)
        return 1
    return 0

if __name__=='__main__':sys.exit(main())
