import json, collections
from pathlib import Path
root=Path(__file__).resolve().parent
b=json.loads((root/'evidencia/blueprints.json').read_text(encoding='utf-8'))
print('BLUEPRINTS',len(b),'ERRORS',[(p,v.get('error')) for p,v in b.items() if v.get('error')])
for name in ['BP_FirstPersonCharacter','BP_PuertaInteriorAuto','BP_Centrifuge','BP_FirstPersonGameMode','BP_PlayerHybridVR','BP_EscenaLimpiezaManager','BP_MetaZone','WP_MenuPrincipal','WB_Ajustes']:
 for p,v in b.items():
  if p.rsplit('/',1)[-1]!=name:continue
  print('\nBP',p,'PARENT',v.get('parent_class'),'GRAPHS',[(k,len(x['nodes']),len(x['connections'])) for k,x in v.get('graphs',{}).items()])
  if name in ['BP_FirstPersonCharacter','BP_PuertaInteriorAuto','BP_Centrifuge','BP_FirstPersonGameMode','BP_PlayerHybridVR','WP_MenuPrincipal']:
   for g,x in v.get('graphs',{}).items():
    if name=='BP_FirstPersonCharacter' and g not in ['AgregarEPP','RecogerEPPs','EventGraph']:continue
    print('GRAPH',g)
    if name!='BP_FirstPersonCharacter' or g!='EventGraph': print('NODES',x['nodes'])
    print('DEFAULTS',[z for z in x['defaults'] if z['value'] and (any(t.lower() in z['pin_name'].lower() for t in ['string','text','duration','Fragmentos','EPP','Hojas','Class','Level','bNewState','time']) or z['value'] in ['300.000000','3','6','5'])])
details=root/'evidencia/asset_details.json'
if details.exists():
 d=json.loads(details.read_text(encoding='utf-8'))
 print('DETAIL_PROGRESS',len(d),collections.Counter(x['class'] for x in d.values()))
 print('SOURCE_FORMATS',collections.Counter(Path(s).suffix.lower() for x in d.values() for s in x.get('source_files',[])))
 print('METADATA_ERRORS',collections.Counter(x.get('error','') for x in d.values() if x.get('error')))
