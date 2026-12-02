"""Read saved Asset Registry tag FString pairs without loading or editing assets."""
import json, struct, re, collections
from pathlib import Path

ROOT=Path(__file__).resolve().parent
PROJECT=ROOT.parents[1]
EV=ROOT/'evidencia'
TAGS=['AssetImportData','Dimensions','SizeX','SizeY','Format','CompressionSettings','Compression','TextureGroup','LODGroup','SRGB','sRGB','NumMips','HasAlphaChannel','NeverStream','VirtualTextureStreaming','LOD Bias','MaxTextureSize','Triangles','Vertices','LODs','Materials','ApproxSize','CollisionComplexity','CollisionPrims','DefaultCollision','NaniteEnabled','NaniteTriangles','NaniteVertices','Skeleton','Parent','Duration','SampleRate','NumChannels','Channels','SoundGroup','CompressionQuality','ResourceSize','DiskSize','FilePath','ImportedFile','SourceFile','Model','BlendMode','MaterialDomain','ShadingModel','TwoSided','NumBones','NumLODs','SequenceLength']

def fstring(b,p):
    if p+4>len(b):raise ValueError('End')
    n=struct.unpack_from('<i',b,p)[0];p+=4
    if not n:return '',p
    if abs(n)>200000 or abs(n)<1:raise ValueError('Length')
    size=n if n>0 else -n*2
    if p+size>len(b):raise ValueError('Boundary')
    v=b[p:p+size]
    if n>0:
        if v[-1:]!=b'\0':raise ValueError('Terminator')
        s=v[:-1].decode('utf-8')
    else:
        if v[-2:]!=b'\0\0':raise ValueError('Terminator')
        s=v[:-2].decode('utf-16-le')
    if any(ord(c)<32 and c not in '\n\r\t' for c in s):raise ValueError('Control')
    return s,p+size

def tag(b,key):
    needle=struct.pack('<i',len(key)+1)+key.encode()+b'\0'
    pos=0;vals=[]
    while True:
        pos=b.find(needle,pos)
        if pos<0:break
        try:
            v,end=fstring(b,pos+len(needle))
            # Metadata tag values are immediately followed by another FString key,
            # or end of tag block. Value-specific validation happens downstream.
            vals.append(v)
        except (ValueError,UnicodeDecodeError,struct.error):pass
        pos+=len(needle)
    return vals[-1] if vals else None

rows=json.loads((EV/'assets_registry.json').read_text(encoding='utf-8'))
details=json.loads((EV/'asset_details.json').read_text(encoding='utf-8'))
saved={};sources=0
for r in rows:
    if '/__External' in r['path']:continue
    ext='.umap' if r['class']=='World' else '.uasset'
    f=PROJECT/'Content'/(r['path'][6:]+ext)
    d={**r,'native_extension':ext}
    if f.exists():
        d['disk_bytes']=f.stat().st_size
        with f.open('rb') as stream:b=stream.read(2*1024*1024)
        d['saved_tags']={k:v for k in TAGS if (v:=tag(b,k)) is not None}
        raw=d['saved_tags'].get('AssetImportData')
        if raw:
            try:
                v=json.loads(raw)
                if isinstance(v,list):d['import_records']=v;d['source_files_saved']=[x['RelativeFilename'] for x in v if isinstance(x,dict) and x.get('RelativeFilename')]
            except json.JSONDecodeError:pass
    if r['path'] in details:d['editor_properties']=details[r['path']]
    d['source_files']=d.get('editor_properties',{}).get('source_files') or d.get('source_files_saved',[])
    sources+=bool(d['source_files'])
    saved[r['path']]=d
(EV/'catalogo_completo.json').write_text(json.dumps(saved,ensure_ascii=False,indent=2),encoding='utf-8')
checks=[]
for p,e in details.items():
    s=saved.get(p,{});t=s.get('saved_tags',{})
    if e.get('source_files') and s.get('source_files_saved'):
        norm=lambda v:Path(v.replace('\\','/')).name.lower()
        checks.append({'path':p,'field':'source_basename','match':[norm(x) for x in e['source_files']]==[norm(x) for x in s['source_files_saved']]})
    if e.get('width') and t.get('Dimensions'):
        nums=re.findall(r'\d+',t['Dimensions'])
        checks.append({'path':p,'field':'dimensions','match':len(nums)>=2 and [e['width'],e['height']]==[int(nums[0]),int(nums[1])]})
    if 'triangles_lod0' in e and t.get('Triangles','').isdigit():checks.append({'path':p,'field':'triangles','match':e['triangles_lod0']==int(t['Triangles'])})
(EV/'validacion_metadatos.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf-8')
for cls in ['StaticMesh','SkeletalMesh','Texture2D','SoundWave','AnimSequence']:
    a=[x for x in saved.values() if x['class']==cls]
    print(cls,'total',len(a),'con_fuente',sum(bool(x['source_files']) for x in a),'formatos',dict(collections.Counter(Path(s).suffix.lower() for x in a for s in x['source_files'])))
print('VALIDACION',len(checks),'COINCIDEN',sum(x['match'] for x in checks),'DIFERENCIAS',[x for x in checks if not x['match']][:10])
print('CATALOGO',len(saved),'CON_FUENTE',sources)
print('MESH_SAMPLE',next(x for x in saved.values() if x['class']=='StaticMesh' and '/Fab/Cuartos/Autoclave' in x['path']))
