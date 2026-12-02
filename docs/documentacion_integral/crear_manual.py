import json,re,csv,collections,html,shutil,zipfile
from pathlib import Path
from datetime import datetime
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from PIL import Image

ROOT=Path(__file__).resolve().parent
PROJECT=ROOT.parents[1]
EV=ROOT/'evidencia'
OUT=ROOT/'entrega'
OUT.mkdir(exist_ok=True)
assets=json.loads((EV/'catalogo_completo.json').read_text(encoding='utf-8'))
registry=json.loads((EV/'assets_registry.json').read_text(encoding='utf-8'))
bps=json.loads((EV/'blueprints.json').read_text(encoding='utf-8'))
lab=json.loads((EV/'lab_actual.json').read_text(encoding='utf-8'))
diagrams=json.loads((ROOT/'diagramas/indice.json').read_text(encoding='utf-8'))
classes=collections.Counter(x['class'] for x in assets.values())

def source(x):return '; '.join(x.get('source_files',[]))
def basename(x):return Path(x.replace('\\','/')).name
def numeric(x,tag,default='Sin dato'):
    return x.get('saved_tags',{}).get(tag,default)
def fmts(x):return ', '.join(sorted(set(Path(s).suffix.lower() or 'sin extensión' for s in x.get('source_files',[])))) or 'Sin fuente registrada'

doc=Document()
sec=doc.sections[0]
sec.page_width=Inches(8.27);sec.page_height=Inches(11.69)
sec.top_margin=Inches(.75);sec.bottom_margin=Inches(.7)
sec.left_margin=Inches(.8);sec.right_margin=Inches(.75)
sec.header_distance=Inches(.28);sec.footer_distance=Inches(.28)
styles=doc.styles
for name in ['Normal','Body Text','Title','Subtitle','Heading 1','Heading 2','Heading 3','Caption']:
    s=styles[name];s.font.name='Arial';s.font.color.rgb=RGBColor(0,0,0)
styles['Normal'].font.size=Pt(10.5)
styles['Normal'].paragraph_format.line_spacing=1.12
styles['Normal'].paragraph_format.space_after=Pt(7)
styles['Title'].font.size=Pt(28)
styles['Title'].font.bold=True
styles['Heading 1'].font.size=Pt(18);styles['Heading 1'].font.bold=True
styles['Heading 1'].paragraph_format.page_break_before=False
styles['Heading 1'].paragraph_format.space_before=Pt(19)
styles['Heading 1'].paragraph_format.space_after=Pt(13)
styles['Heading 2'].font.size=Pt(13);styles['Heading 2'].font.bold=True
styles['Heading 2'].paragraph_format.space_before=Pt(12)
styles['Heading 2'].paragraph_format.space_after=Pt(6)
styles['Heading 3'].font.size=Pt(11);styles['Heading 3'].font.bold=True
styles['Caption'].font.size=Pt(9)
styles['Caption'].paragraph_format.space_before=Pt(6)
styles['Caption'].paragraph_format.space_after=Pt(6)
styles['Caption'].paragraph_format.keep_with_next=True
doc.core_properties.title='Documentación técnica del simulador de riesgos laborales UPEC'
doc.core_properties.subject='Arquitectura elaboración procesos y catálogo de recursos'
doc.core_properties.author='Proyecto Lab Riesgos UPEC'
doc.core_properties.keywords='UPEC Unreal Engine Blueprints documentación técnica'

footer=sec.footer.paragraphs[0];footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
footer.add_run('UPEC  |  Documentación técnica  |  ').font.size=Pt(8)
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');footer._p.append(field)

def text(p,s):
    chunks=re.split(r'(\*\*.*?\*\*)',s)
    for c in chunks:
        r=p.add_run(c[2:-2] if c.startswith('**') else c)
        if c.startswith('**'):r.bold=True
    return p

def bookmark(p,name):
    b=OxmlElement('w:bookmarkStart');b.set(qn('w:id'),str(bookmark.count));b.set(qn('w:name'),name)
    e=OxmlElement('w:bookmarkEnd');e.set(qn('w:id'),str(bookmark.count));bookmark.count+=1
    p._p.insert(0,b);p._p.append(e)
bookmark.count=1

def heading(s,level=1):
    p=doc.add_heading(s,level=level)
    if level==1:bookmark(p,'cap_'+str(bookmark.count))
    return p

def table(headers,rows,widths=None):
    t=doc.add_table(rows=1,cols=len(headers));t.alignment=WD_TABLE_ALIGNMENT.CENTER
    t.autofit=False
    if widths is None:
        widths=([2.0,4.72] if len(headers)==2 else [1.5,2.4,2.82] if len(headers)==3 else [6.72/len(headers)]*len(headers))
    for i,w in enumerate(widths):t.columns[i].width=Inches(w)
    for i,h in enumerate(headers):t.rows[0].cells[i].text=str(h)
    repeat=OxmlElement('w:tblHeader');t.rows[0]._tr.get_or_add_trPr().append(repeat)
    for r in rows:
        cells=t.add_row().cells
        for i,v in enumerate(r[:len(headers)]):cells[i].text=str(v)
    for ri,row in enumerate(t.rows):
        cant=OxmlElement('w:cantSplit');row._tr.get_or_add_trPr().append(cant)
        for ci,c in enumerate(row.cells):
            c.width=Inches(widths[ci]);c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            pr=c._tc.get_or_add_tcPr()
            borders=OxmlElement('w:tcBorders')
            for edge in ['top','left','bottom','right']:
                e=OxmlElement('w:'+edge);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'5');e.set(qn('w:color'),'D9D9D9');borders.append(e)
            pr.append(borders)
            margins=OxmlElement('w:tcMar')
            for edge,val in [('top','75'),('bottom','75'),('left','90'),('right','90')]:
                e=OxmlElement('w:'+edge);e.set(qn('w:w'),val);e.set(qn('w:type'),'dxa');margins.append(e)
            pr.append(margins)
            shd=OxmlElement('w:shd');shd.set(qn('w:fill'),'243E50' if ri==0 else 'F2F6F8' if ri%2==0 else 'FFFFFF');pr.append(shd)
            for p in c.paragraphs:
                p.paragraph_format.space_after=Pt(2);p.paragraph_format.space_before=Pt(1)
                p.paragraph_format.line_spacing=1.03
                for r in p.runs:
                    r.font.size=Pt(9)
                    if ri==0:r.bold=True;r.font.color.rgb=RGBColor(255,255,255)
    doc.add_paragraph().paragraph_format.space_after=Pt(1)
    return t

# Cover
doc.add_paragraph('UNIVERSIDAD POLITÉCNICA ESTATAL DEL CARCHI').runs[0].font.size=Pt(11)
doc.add_paragraph('Proyecto de laboratorio de microbiología y biotecnología')
p=doc.add_paragraph('Documentación técnica del simulador de riesgos laborales UPEC','Title')
doc.add_paragraph('Arquitectura elaboración procesos y recursos',style='Subtitle')
doc.add_paragraph('Manual de consulta y preparación de la defensa técnica')
doc.add_paragraph('Revisión del 4 de noviembre de 2026')
doc.add_paragraph('Modalidad evaluada  |  No inmersiva con teclado y ratón\nParticipantes  |  32\nMotor  |  Unreal Engine 5.7')
doc.add_paragraph('El manual recorre la estructura del proyecto, sus actividades, la interacción contextual, los modelos, las texturas, los materiales, la configuración y la distribución. Se acompaña de un catálogo local de recursos y fichas de Blueprints para localizar los detalles de implementación.')
p=doc.add_paragraph('Lectura recomendada para la presentación');p.runs[0].bold=True
doc.add_paragraph('Comenzar por la guía de lectura y los diagramas de arquitectura y recorrido. Revisar después las condiciones de cada fase y practicar las respuestas técnicas. Consultar el catálogo cuando se necesite una ruta, un formato de origen o una propiedad concreta.')
doc.add_page_break()
p=doc.add_paragraph('Contenido');p.runs[0].bold=True;p.runs[0].font.size=Pt(18)
toc=doc.add_paragraph();f=OxmlElement('w:fldSimple');f.set(qn('w:instr'),'TOC \\o "1-1" \\h \\z \\u');toc._p.append(f)

# Main authored content.
lines=(ROOT/'manual_base.md').read_text(encoding='utf-8').splitlines()
i=0;fig=0;chapter=0
while i<len(lines):
    line=lines[i].strip()
    if not line:i+=1;continue
    if line.startswith('# '):i+=1;continue
    if line.startswith('## '):
        chapter+=1;p=heading(f'{chapter} {line[3:]}',1)
        i+=1;continue
    if line.startswith('### '):heading(line[4:],2);i+=1;continue
    if line.startswith('[[DIAGRAMA:'):
        key=line[len('[[DIAGRAMA:'):-2];fig+=1
        cp=doc.add_paragraph(f'Figura {fig}  {diagrams[key]["title"]}',style='Caption')
        p=doc.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER
        w,h=Image.open(ROOT/'diagramas'/(key+'.png')).size
        width=min(6.6,6.65*w/h)
        run=p.add_run();run.add_picture(str(ROOT/'diagramas'/(key+'.png')),width=Inches(width))
        pic=run._r.xpath('.//wp:docPr')
        if pic:pic[0].set('descr',diagrams[key]['title'])
        i+=1;continue
    if line.startswith('|'):
        block=[]
        while i<len(lines) and lines[i].strip().startswith('|'):
            cells=[x.strip() for x in lines[i].strip().strip('|').split('|')]
            if not all(re.fullmatch(r'[:\- ]+',c or '-') for c in cells):block.append(cells)
            i+=1
        if block:table(block[0],block[1:])
        continue
    para=[]
    while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','|','[[')):
        para.append(lines[i].strip());i+=1
    if para:text(doc.add_paragraph(),' '.join(para))

heading('Anexo A Inventario cuantitativo del proyecto',1)
doc.add_paragraph('Las cifras siguientes separan los recursos de contenido de los paquetes de actores externos. El catálogo conserva todas las rutas de recursos registradas y una tabla independiente para los actores del mapa consultado. Los recursos de respaldo se identifican por su nombre y no equivalen a nuevas actividades.')
table(['Tipo de recurso','Cantidad'],[(k,str(classes[k])) for k in ['World','Blueprint','WidgetBlueprint','AnimBlueprint','StaticMesh','SkeletalMesh','Texture2D','TextureCube','Material','MaterialInstanceConstant','MaterialFunction','SoundWave','SoundCue','AnimSequence','AnimMontage','Skeleton','InputAction','InputMappingContext','FileMediaSource','MediaPlayer','MediaTexture']])
table(['Medida','Resultado'],[
('Recursos de contenido del catálogo',str(len(assets))),
('Entradas totales del registro con actores externos',str(len(registry))),
('Actores leídos en Lab_Despues',str(len(lab['actors']))),
('Mallas estáticas distintas referidas por esos actores',str(len({m['mesh'] for a in lab['actors'] for m in a['meshes'] if m['mesh']}))),
('Blueprints y widgets con ficha de introspección',str(len(bps))),
('Diagramas funcionales del manual',str(len(diagrams))),
('Recursos con archivo de origen registrado',str(sum(bool(x['source_files']) for x in assets.values())))])
heading('Formatos de origen registrados',2)
fmtrows=[]
for cls in ['StaticMesh','SkeletalMesh','Texture2D','SoundWave','AnimSequence']:
    counter=collections.Counter(Path(s).suffix.lower() or 'sin extensión' for a in assets.values() if a['class']==cls for s in a['source_files'])
    for ext,num in sorted(counter.items()):fmtrows.append((cls,ext,str(num)))
table(['Tipo nativo','Extensión de origen','Referencias de origen'],fmtrows)
doc.add_paragraph('Se cuentan referencias de importación, no archivos de producción únicos. Una fuente GLB o FBX puede producir varias mallas, materiales o animaciones. Un recurso sin ruta de origen registrada puede haber sido creado en Unreal, incorporado como asset nativo o conservar metadatos distintos; la ausencia del dato no prueba un formato de origen.')
heading('Distribución por colecciones',2)
folders=collections.defaultdict(collections.Counter)
for a in assets.values():folders[a['path'].split('/')[2]][a['class']]+=1
table(['Colección','Assets','Composición principal'],[(k,str(sum(c.values())),', '.join(f'{a} {n}' for a,n in c.most_common(4))) for k,c in sorted(folders.items(),key=lambda x:-sum(x[1].values()))])

heading('Anexo B Instancias que regulan el recorrido',1)
doc.add_paragraph('La consulta del mapa actual permite precisar el orden de EPP y los objetivos de limpieza. Los nombres internos de algunos objetos conservan E en su texto, mientras que el recorrido de recogida utiliza R. El índice y la conexión vigente del input son los datos que definen el comportamiento.')
epp=[a for a in lab['actors'] if a['class'].split('.')[-1]=='BP_ItemEPP_C']
table(['Instancia','Índice','Referencia previa'],[(a['label'],str(a['properties'].get('IndiceOrden')),basename(str(a['properties'].get('PrevioEPP') or 'Ninguna'))) for a in sorted(epp,key=lambda a:a['properties'].get('IndiceOrden',99))])
char=next(a for a in lab['actors'] if a['class'].split('.')[-1]=='BP_FirstPersonCharacter_C')
table(['Estado de la instancia','Valor'],list(char.get('properties',{}).items()))
doors=[a for a in lab['actors'] if 'PuertaInterior' in a['class']]
table(['Puerta colocada','RequiereEPPs'],[(a['label'],str(a.get('properties',{}).get('RequiereEPPs'))) for a in doors])
arrows=[a for a in lab['actors'] if 'TourArrow' in a['class']]
table(['Guía colocada','Hidden In Game','Tags'],[(a['label'],str(a['hidden_in_game']),', '.join(a['tags']) or 'Sin tag') for a in arrows])
doc.add_paragraph('Las guías anteriores estaban ocultas en las propiedades de las instancias durante la lectura del editor. La visibilidad posterior depende de BeginPlay y de las transiciones del recorrido. Por ello, una observación inicial de las propiedades no sustituye la comprobación de su activación durante el juego.')

heading('Anexo C Fichas de Blueprints principales',1)
doc.add_paragraph('Las fichas relacionan ruta, herencia, componentes y funciones. La consulta completa con todas las variables, firmas, nodos, conexiones y valores de pines se encuentra en el catálogo HTML y los JSON de evidencia. Las métricas de grafos incluyen nodos auxiliares y comentarios; no representan líneas de código ni una medida aislada de calidad.')
keynames=['BP_FirstPersonCharacter','BP_PlayerHybridVR','BP_ItemEPP','BP_PuertaInteriorAuto','BP_PuertaPrincipal','BP_EscenaLimpiezaManager','BP_MatrazRota','BP_Pinza','BP_TachoCort','BP_FuenteCalor','BP_GuantesTermicos','VasoJuego','BP_Autoclave','BP_TourArrow','BP_MetaZone','BP_ZonaGuiaIncidente','BP_PuntoColocacionLetrero','BP_Toallas','BP_BasureroResiduos','BP_TachoAmarillo','BP_TachoRojo','WP_MenuPrincipal','WD_Pausa','WB_Ajustes']
for name in keynames:
    matches=[v for p,v in bps.items() if p.rsplit('/',1)[-1]==name]
    if not matches:continue
    b=matches[0];heading(name.replace('_',' '),2)
    doc.add_paragraph(b['blueprint_path'])
    gs=b.get('graphs',{});nodes=sum(len(g['nodes']) for g in gs.values());edges=sum(len(g['connections']) for g in gs.values())
    doc.add_paragraph(f"Clase padre {b.get('parent_class')}  |  Variables {len(b.get('variables',[]))}  |  Grafos {len(gs)}  |  Nodos consultados {nodes}  |  Conexiones {edges}")
    comps=b.get('components',[])
    if comps:doc.add_paragraph('Componentes: '+', '.join(f"{c['component_name']} ({c['component_class']})" for c in comps)+'.')
    functions=[f for f in b.get('functions',[]) if not f['function_name'].startswith(('ExecuteUbergraph','InpActEvt_'))]
    if functions:doc.add_paragraph('Funciones y eventos: '+', '.join(f['function_name'] for f in functions)+'.')
    vs=b.get('variables',[])
    if name=='BP_FirstPersonCharacter':
        table(['Variable','Tipo'],[(v['variable_name'],v['variable_type']) for v in vs])
    elif name in ['BP_ItemEPP','BP_EscenaLimpiezaManager','BP_TourArrow','BP_MetaZone','VasoJuego','BP_PuertaInteriorAuto']:
        table(['Variable','Tipo'],[(v['variable_name'],v['variable_type']) for v in vs])

heading('Anexo D Modelos y texturas de referencia',1)
doc.add_paragraph('El catálogo contiene una fila por recurso. En estas tablas se seleccionan ejemplos reconocibles para explicar los formatos y la complejidad. Los valores guardados son metadatos del asset en disco; la consulta de propiedades del editor se conserva por separado cuando está disponible.')
meshes=[a for a in assets.values() if a['class']=='StaticMesh']
terms=['Autoclave','Matraz','Matras','Pinza','Tacho','toalla','Bata','Gorro','Guantes','Gafas','Mascarilla','puerta','Estanteria','Esterilizadora','Letrero','Centrifuge']
chosen=[]
for term in terms:
    hits=[a for a in meshes if term.lower() in a['path'].lower()]
    if hits:
        a=next((x for x in hits if x['source_files']),hits[0])
        if a not in chosen:chosen.append(a)
for a in chosen:
    heading(a['name'].replace('_',' '),2)
    doc.add_paragraph(a['path'])
    table(['Dato','Valor'],[
      ('Tipo y extensión interna',a['class']+' '+a['native_extension']),('Formato de origen',fmts(a)),
      ('Archivo de origen','; '.join(basename(s) for s in a['source_files']) or 'Sin ruta registrada'),
      ('Triángulos guardados',numeric(a,'Triangles')),('Vértices guardados',numeric(a,'Vertices')),
      ('Niveles LOD',numeric(a,'LODs')),('Materiales',numeric(a,'Materials')),
      ('Colisión',numeric(a,'CollisionComplexity')),('Tamaño nativo en disco',f"{a.get('disk_bytes',0)/1024/1024:.2f} MB")])
heading('Texturas con mayor dimensión registrada',2)
tex=[a for a in assets.values() if a['class']=='Texture2D']
def resolution(a):
    v=a.get('editor_properties',{});nums=re.findall(r'\d+',numeric(a,'Dimensions',''))
    return (int(nums[0]),int(nums[1])) if len(nums)>=2 else (v.get('width',0),v.get('height',0))
largest=sorted(tex,key=lambda a:resolution(a)[0]*resolution(a)[1],reverse=True)[:16]
table(['Textura','Dimensiones','Origen'],[(a['name'],str(resolution(a)[0])+' x '+str(resolution(a)[1]),fmts(a)) for a in largest],[3.5,1.1,2.12])

heading('Anexo E Precisiones verificadas para la defensa',1)
table(['Tema','Dato vigente','Precisión'],[
('Modalidad evaluada','Teclado y ratón con 32 personas','Capacidad de VR separada de la evaluación'),
('EPP','Bata 0 gorro 1 mascarilla 2 gafas 3 guantes 4','Índices confirmados en Lab_Despues'),
('Puertas','Timeline y Lerp en el grafo actual','Las notas antiguas describían otro estado'),
('Vidrio','FragmentosTotal igual a 3','Se confirma en la instancia y avanza al depositar'),
('Hojas','HojasNecesarias igual a 3','Se confirma en la instancia'),
('Ray tracing','Desactivado','Valor persistente y consulta de sesión'),
('Reflexiones','Screen Space con valor 2','No describirlo como reflexiones Lumen'),
('Flecha de EPP','Instancia BP_TourArrow oculta en lectura actual','El problema antiguo de visibilidad inicial debe reevaluarse'),
('Centrífuga','Construcción visual consultada','No atribuir actividad educativa operativa sin prueba'),
('Carga','Pantalla y espera de tres segundos','No equivale a porcentaje real o precarga demostrada'),
('NPC','Advertencias de referencias ausentes al abrir mapa','Revisar recursos YoHablando texture_0_Mat y YoAnima en /Game/Fab/NPC/Yo'),
('Optimización','Opciones de calidad y render configuradas','No presentar mejoras numéricas sin medición')])

heading('Anexo F Uso del catálogo y evidencia',1)
doc.add_paragraph('Abrir Catalogo_tecnico_UPEC.html en un navegador. La pestaña de recursos permite filtrar por nombre, ruta, tipo o archivo de origen; al seleccionar un recurso aparecen sus propiedades guardadas y las consultadas al editor. La sección de Blueprints permite elegir la clase y el grafo para consultar variables, componentes, funciones, nodos y conexiones. La sección de actores relaciona instancias con mallas y materiales del laboratorio.')
table(['Archivo o directorio','Uso'],[
('Catalogo_tecnico_UPEC.html','Consulta local de recursos Blueprints y actores'),
('inventarios/recursos.csv','Todos los recursos de contenido y fuentes'),
('inventarios/modelos.csv','StaticMesh y SkeletalMesh con geometría y origen'),
('inventarios/texturas.csv','Texturas con dimensiones y configuración'),
('inventarios/blueprints.csv','Clases padres y métricas de grafos'),
('inventarios/variables.csv','Variables y tipos de todas las fichas'),
('inventarios/actores_lab.csv','Clases y propiedades de actores colocados'),
('evidencia','Consultas de recursos grafos y propiedades'),
('diagramas','Imágenes PNG y fuentes Mermaid editables'),
('FUENTES_Y_ALCANCE.txt','Método de extracción cobertura y límites')])

for element in [doc.element,doc.styles.element]:
    for border in element.xpath('.//w:pBdr'):
        border.getparent().remove(border)
path=OUT/'Manual_tecnico_UPEC.docx';doc.save(path)

# CSV annexes with UTF-8 BOM for desktop spreadsheet software.
inv=OUT/'inventarios';inv.mkdir(exist_ok=True)
def csvwrite(name,headers,rows):
    with (inv/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(headers);w.writerows(rows)
allassets=sorted(assets.values(),key=lambda a:a['path'])
csvwrite('recursos.csv',['ruta','nombre','tipo','extension_nativa','bytes_en_disco','formato_origen','fuentes'],[(a['path'],a['name'],a['class'],a['native_extension'],a.get('disk_bytes'),fmts(a),source(a)) for a in allassets])
csvwrite('modelos.csv',['ruta','tipo','formato_origen','fuentes','triangulos_guardados','vertices_guardados','lods','materiales','colision','nanite_asset','bytes'],[(a['path'],a['class'],fmts(a),source(a),numeric(a,'Triangles',''),numeric(a,'Vertices',''),numeric(a,'LODs',''),numeric(a,'Materials',''),numeric(a,'CollisionComplexity',''),numeric(a,'NaniteEnabled',''),a.get('disk_bytes')) for a in allassets if a['class'] in ['StaticMesh','SkeletalMesh']])
csvwrite('texturas.csv',['ruta','formato_origen','fuentes','ancho_guardado','alto_guardado','formato_guardado','compresion_guardada','srgb_guardado','grupo_guardado','max_size_guardado','tags_guardados'],[(a['path'],fmts(a),source(a),*resolution(a),numeric(a,'Format',''),numeric(a,'CompressionSettings',''),numeric(a,'SRGB',''),numeric(a,'LODGroup',''),numeric(a,'MaxTextureSize',''),json.dumps(a.get('saved_tags',{}),ensure_ascii=False)) for a in allassets if a['class'] in ['Texture2D','TextureCube']])
csvwrite('blueprints.csv',['ruta','padre','variables','componentes','funciones','grafos','nodos','conexiones'],[(p,b.get('parent_class'),len(b.get('variables',[])),len(b.get('components',[])),len(b.get('functions',[])),len(b.get('graphs',{})),sum(len(g['nodes']) for g in b.get('graphs',{}).values()),sum(len(g['connections']) for g in b.get('graphs',{}).values())) for p,b in sorted(bps.items())])
csvwrite('variables.csv',['blueprint','variable','tipo','categoria','publica','expuesta','valor_consulta'],[(p,v['variable_name'],v['variable_type'],v['category'],v['is_public'],v['is_exposed'],v.get('default_value','')) for p,b in sorted(bps.items()) for v in b.get('variables',[])])
csvwrite('actores_lab.csv',['etiqueta','clase','ubicacion','oculto_juego','tags','propiedades','mallas'],[(a['label'],a['class'],a['location'],a['hidden_in_game'],','.join(a['tags']),json.dumps(a.get('properties',{}),ensure_ascii=False),';'.join(m['mesh'] for m in a['meshes'])) for a in lab['actors']])

# Offline viewer. User data is rendered with textContent to preserve it as data.
template=(ROOT/'catalogo_template.html').read_text(encoding='utf-8')
payload=json.dumps({'assets':list(assets.values()),'bps':bps,'lab':lab,'diagrams':diagrams},ensure_ascii=False).replace('</','<\\/')
(OUT/'Catalogo_tecnico_UPEC.html').write_text(template.replace('/*PAYLOAD*/',payload),encoding='utf-8')
shutil.copytree(ROOT/'diagramas',OUT/'diagramas',dirs_exist_ok=True)
evout=OUT/'evidencia';evout.mkdir(exist_ok=True)
for name in ['assets_registry.json','catalogo_completo.json','blueprints.json','lab_actual.json','validacion_metadatos.json']:
    shutil.copy2(EV/name,evout/name)
(OUT/'FUENTES_Y_ALCANCE.txt').write_text('''DOCUMENTACION TECNICA UPEC\nFecha de referencia: 4 de noviembre de 2026, America/Guayaquil.\nModalidad de evaluación declarada: teclado y ratón, no inmersiva, 32 participantes.\n\nFUENTES\nDescriptor .uproject, Config, Source, MIGRACION.md y documentación técnica del 3 de octubre de 2026. Consultas VibeUE del registro, 166 fichas de Blueprints y actores de Lab_Despues. Referencias Epic Games, Davis 1989 y Brooke 1996 citadas en el manual.\n\nMETODO DE RECURSOS\nEl registro identifica tipos y rutas. Las propiedades expuestas por el editor se consultaron para una parte de los recursos. El catálogo se completó leyendo exclusivamente pares FString de metadatos guardados en las cabeceras de .uasset/.umap, sin importar ni escribir recursos. AssetImportData se interpreta como JSON estructurado. El archivo validacion_metadatos.json contrasta las fuentes y métricas con propiedades del editor cuando ambas están disponibles. Se conserva la distinción entre propiedades guardadas y propiedades de la consulta del editor. La ausencia de una ruta de origen no acredita una extensión ni la autoría.\n\nCOBERTURA\nEl catálogo de recursos excluye paquetes de actores externos para no contarlos como modelos únicos. El registro completo se conserva. Las fichas de grafos excluyen copias BAK y Backups y consultan EventGraph y funciones identificadas; no equivalen a un volcado de todos los tipos de grafos especiales de materiales, Control Rig o animación. Los JSON conservan conexiones y valores expuestos.\n\nVALIDACION FUNCIONAL\nLa documentación inspecciona código, grafos, propiedades y configuración. No ejecuta una nueva evaluación con participantes ni certifica todas las rutas en Play. La matriz del manual es una guía para verificar la versión de demostración. La carga del mapa mostró referencias ausentes de un NPC, detalladas en el manual. No se modificaron intencionadamente Blueprints, contenido o configuración del proyecto ni se guardó el mapa.\n\nRESULTADOS ACADEMICOS\nEl enfoque principal es técnico. Los resultados cuantitativos de TAM/SUS permanecen en el informe de evaluación del autor y no se inventan en este manual.\n''',encoding='utf-8')
print('DOCX',path,'WORDS',sum(len(p.text.split()) for p in doc.paragraphs),'TABLES',len(doc.tables),'FIGURES',fig)
print('CATALOG',len(assets),'BLUEPRINTS',len(bps),'ACTORS',len(lab['actors']))
