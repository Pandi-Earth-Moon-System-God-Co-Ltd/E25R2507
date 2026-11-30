#!/usr/bin/env python3
"""Offline regression for Kenney ZIP importer: standard library only."""
import importlib.util,io,json,struct,tempfile,zipfile
from pathlib import Path
root=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('kenney_installer',root/'install-kenney.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def glb_fixture():
    # Real glTF2 GLB structure with positions and indexed triangle.
    vertices=struct.pack('<9f',0,0,0,1,0,0,0,1,0)
    indices=struct.pack('<3H',0,1,2)
    binary=vertices+indices+b'\x00\x00'
    gltf={'asset':{'version':'2.0'},'buffers':[{'byteLength':len(binary)}],
          'bufferViews':[{'buffer':0,'byteOffset':0,'byteLength':36},{'buffer':0,'byteOffset':36,'byteLength':6}],
          'accessors':[{'bufferView':0,'componentType':5126,'count':3,'type':'VEC3'},
                       {'bufferView':1,'componentType':5123,'count':3,'type':'SCALAR'}],
          'meshes':[{'primitives':[{'attributes':{'POSITION':0},'indices':1}]}],
          'nodes':[{'mesh':0}], 'scenes':[{'nodes':[0]}], 'scene':0}
    js=json.dumps(gltf,separators=(',',':')).encode();js+=b' ' * ((-len(js))%4)
    return struct.pack('<4sII',b'glTF',2,12+8+len(js)+8+len(binary))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(binary),b'BIN\0')+binary

blob=glb_fixture()
assert m.read_glb(blob)[0]['asset']['version']=='2.0'
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'fixture.zip'
    with zipfile.ZipFile(p,'w') as z:
        z.writestr('Models/GLB format/machine.glb',blob)
    with zipfile.ZipFile(p) as z: info=z.getinfo('Models/GLB format/machine.glb')
    model=m.extract_model_from_glb(p,info,'machine','machine')
    assert model and len(model['parts'])==1 and len(model['parts'][0]['v'])==24, model
    assert model['parts'][0]['v'][1]==0
    model['id']='factory-kit:machine'
    assert m.choose_models([model])['machine:default']==model['id']
assert m.create_audio_map([{'name':'footstep00','pack':'rpg-audio','size':11200,'url':'assets/kenney/audio/footstep00.ogg'}])['step']
assert m.group_for_model('blocky-characters','zombie')=='enemy'
assert m.group_for_model('factory-kit','crusher')=='machine'
print('✓ Kenney glTF2 GLB parsing + triangle conversion')
print('✓ Model selection for machines and hostile characters')
print('✓ Sound-event mapping with real filenames')
