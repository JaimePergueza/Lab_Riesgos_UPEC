import json,re,collections,hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from pypdf import PdfReader
import pypdfium2 as pdfium

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'entrega';QA=ROOT/'qa';QA.mkdir(exist_ok=True)
pdf=OUT/'Manual_tecnico_UPEC.pdf'
r=PdfReader(str(pdf));pd=pdfium.PdfDocument(str(pdf))
counts=[]
for i,p in enumerate(r.pages):
    text=p.extract_text() or '';counts.append(len(text.strip()))
    img=pd[i].render(scale=1.5).to_pil().convert('RGB')
    img.save(QA/f'page-{i+1}.png')
    if '\ufffd' in text:print('REPLACEMENT_CHARACTER',i+1)
    if len(text.strip())<90:print('LOW_TEXT',i+1,repr(text[:120]))
print('PDF_PAGES',len(r.pages),'CHARS',sum(counts))
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',22)
for start in range(0,len(r.pages),6):
    ims=[]
    for i in range(start,min(start+6,len(r.pages))):
        im=Image.open(QA/f'page-{i+1}.png');im.thumbnail((445,630))
        frame=Image.new('RGB',(465,675),'#dce4e9');frame.paste(im,((465-im.width)//2,35))
        ImageDraw.Draw(frame).text((12,6),f'Página {i+1}',font=font,fill='black');ims.append(frame)
    sheet=Image.new('RGB',(465*3,675*2),'#dce4e9')
    for j,im in enumerate(ims):sheet.paste(im,((j%3)*465,(j//3)*675))
    sheet.save(QA/f'resumen-{start+1:03d}.png')
(QA/'estructura_pdf.json').write_text(json.dumps({'pages':len(r.pages),'characters_per_page':counts},indent=2),encoding='utf-8')
print('CONTACT_SHEETS',len(list(QA.glob('resumen-*.png'))))
