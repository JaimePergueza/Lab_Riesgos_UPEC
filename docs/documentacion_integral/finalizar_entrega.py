import json,csv,re,shutil,hashlib,zipfile
from pathlib import Path
from pypdf import PdfReader
from docx import Document

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'entrega'
pdf=PdfReader(OUT/'Manual_tecnico_UPEC.pdf')
doc=Document(OUT/'Manual_tecnico_UPEC.docx')
text='\n'.join(p.extract_text() or '' for p in pdf.pages)
assert len(pdf.pages)==71
assert '[[DIAGRAMA:' not in text
assert len(doc.inline_shapes)==23
assert '32' in text and 'no inmersiva' in text
counts={}
for f in (OUT/'inventarios').glob('*.csv'):
    with f.open(encoding='utf-8-sig',newline='') as stream:counts[f.name]=sum(1 for _ in csv.reader(stream))-1
assert counts['recursos.csv']==2567
assert counts['modelos.csv']==575
assert counts['texturas.csv']==788
assert counts['blueprints.csv']==166
assert counts['actores_lab.csv']==831
shutil.copy2(ROOT/'manual_base.md',OUT/'Manual_fuente.md')
(OUT/'LEER_PRIMERO.txt').write_text('''DOCUMENTACION DEL SIMULADOR UPEC\n\n1. Manual_tecnico_UPEC.pdf: lectura y presentación, 71 páginas.\n2. Manual_tecnico_UPEC.docx: versión editable con índice actualizado.\n3. Catalogo_tecnico_UPEC.html: abrir en un navegador para consultar recursos, Blueprints y actores. Mantenerlo junto a las carpetas del paquete para visualizar los diagramas.\n4. inventarios: tablas CSV en UTF-8 con rutas y propiedades.\n5. diagramas: 23 imágenes y sus fuentes Mermaid editables.\n6. evidencia: datos que sustentan las fichas y el inventario.\n7. FUENTES_Y_ALCANCE.txt: método y límites de la documentación.\n\nPara estudiar primero: capítulos 1 y 4, los diagramas de actividades y el capítulo 30 de preguntas técnicas. El guion de exposición está en el capítulo 31.\n\nLa modalidad evaluada fue no inmersiva con teclado y ratón y participaron 32 personas. La adaptación a visor se documenta como una capacidad técnica separada.\n''',encoding='utf-8')
qa={'pdf_pages':len(pdf.pages),'figures':len(doc.inline_shapes),'tables':len(doc.tables),'csv_records':counts,'catalog_browser':'Filtros de modelos ficha recurso grafo personaje propiedades de actor y diagrama de arquitectura comprobados con navegador local','renderer':'Microsoft Word por su modelo de objetos; render_docx.py no dispuso de LibreOffice en este entorno Windows','visual_review':'Páginas renderizadas a PNG y revisadas; se corrigieron bordes de título y páginas residuales.','sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [OUT/'Manual_tecnico_UPEC.docx',OUT/'Manual_tecnico_UPEC.pdf']}}
(ROOT/'qa/validacion_final.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding='utf-8')
archive=ROOT/'Documentacion_completa_UPEC.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for f in OUT.rglob('*'):
        if f.is_file() and not f.name.startswith('~$'):z.write(f,Path('Documentacion_UPEC')/f.relative_to(OUT))
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    print('ZIP_FILES',len(z.namelist()))
print(json.dumps(qa,ensure_ascii=False,indent=2))
print('ZIP',archive,'BYTES',archive.stat().st_size)
