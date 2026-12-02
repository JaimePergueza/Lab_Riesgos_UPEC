from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import textwrap, json

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'diagramas'
OUT.mkdir(exist_ok=True)
FONT=Path('C:/Windows/Fonts/arial.ttf')
BOLD=Path('C:/Windows/Fonts/arialbd.ttf')
DIAGRAMS={}

def linear(key,title,steps):
    DIAGRAMS[key]={'title':title,'nodes':[(str(i),s,'box',1,i) for i,s in enumerate(steps)],'edges':[(str(i),str(i+1),'') for i in range(len(steps)-1)]}

def branch(key,title,steps,decision,negative,repeat=None):
    nodes=[(str(i),s,'decision' if i==decision else 'box',1,i) for i,s in enumerate(steps)]
    nodes.append(('no',negative,'box',2,decision))
    edges=[(str(i),str(i+1),'Sí' if i==decision else '') for i in range(len(steps)-1)]
    edges.append((str(decision),'no','No'))
    if repeat is not None:edges.append(('no',str(repeat),'Reintentar'))
    DIAGRAMS[key]={'title':title,'nodes':nodes,'edges':edges}

linear('recorrido','Recorrido completo',['Menú y bienvenida','Colocar cinco EPP en orden','Acceso y riesgo térmico','Trasladar matraz al autoclave','Video del incidente','Delimitar con dos letreros','Colocar tacho y tomar pinza','Recoger y depositar tres fragmentos','Aplicar tres hojas y recoger papel','Trasladar tacho y disponer residuos','Simulador completado'])
linear('arquitectura','Responsabilidades del sistema',['Configuración y mapas\nArranque y entorno','GameMode y PlayerController\nClases de juego y entrada','Personaje principal\nObjetivo mirado y estados','Actores interactivos\nObjetos y destinos','Widgets UMG y multimedia\nInstrucciones y resultados','Adaptación C++ opcional\nVisor mandos y panel VR'])
linear('estados','Progresión mediante condiciones',['EPP incompletos\nAcceso condicionado bloqueado','Cinco EPP aceptados\nTieneEPPs verdadero','Guantes térmicos y fuente apagada\nMatraz disponible','Matraz colocado\nIncidente habilitado','Dos letreros y tacho colocado\nPinza disponible','Tres depósitos de vidrio\nToallas disponibles','Tres hojas y papel depositado\nTraslado final habilitado','Depósito final aceptado\nFin del recorrido'])
linear('produccion','Flujo de elaboración y mantenimiento',['Definir actividad y criterio de avance','Preparar modelos texturas y audio','Importar y crear assets nativos','Montar laboratorio y destinos','Programar eventos y condiciones','Integrar instrucciones y feedback','Comprobar recorrido y errores','Cocinar empaquetar y verificar'])
branch('trazado','Detección contextual',['Actualizar mirada desde la cámara','Ejecutar trazado y obtener hit','Objetivo válido y fase autorizada','Guardar Actor o componente','Mostrar prompt y resaltado','Entrada E o R ejecuta la rama'],2,'Limpiar objetivo y retirar prompt',0)
branch('transporte','Tomar transportar y colocar',['Mirar objeto y pulsar R','Se cumplen requisitos','Guardar referencia de transporte','Vincular al punto de sujeción','Mirar destino válido y pulsar R','Separar y colocar en destino','Limpiar referencias y avanzar'],1,'Mostrar requisito pendiente',0)
linear('menu','Inicio y transición de mapa',['Abrir MenuPrincipal','Construct abre y reproduce video','Botón inicio o Enter','Crear WB_PantallaCarga','Mostrar y esperar tres segundos','Open Level hacia Lab_Despues','Entregar control al juego'])
linear('bienvenida','Bienvenida y guías',['Entrar en zona de bienvenida','Presentar audio y subtítulos','Continuar y retirar interfaz','Seguir flecha del objetivo actual','Entrar en zona de llegada','Mostrar siguiente guía','Retirar guía o zona ya utilizada'])
branch('epp','Equipamiento personal',['Mirar EPP y pulsar R','IndiceOrden coincide con EPP_Contador','Gesto y representación del elemento','Incrementar contador y marcar checklist','Repetir hasta completar cinco','Activar TieneEPPs y fin de fase'],1,'Orden Incorrecto\nAudio y gesto de rechazo',0)
branch('puertas','Acceso y movimiento de puertas',['Entrar en volumen y mostrar prompt','Pulsar E','Sin requisito o TieneEPPs verdadero','Retirar prompt y reproducir gesto','Esperar 0,33 segundos','Timeline y Lerp abren la puerta','Salir del volumen','Timeline inversa cierra la puerta'],2,'Alerta EPP\nMantener bloqueo',1)
branch('termico','Control del riesgo térmico',['Iniciar área y sonido de ebullición','Tomar guantes y apagar fuente','Guantes y apagado confirmados','Tomar matraz con R','Transportar al autoclave','Colocar con R y marcar checklist','Dar paso al incidente'],2,'Mostrar condición pendiente',1)
linear('video','Reproducción y salida del incidente',['Evento de transición del ejercicio','Abrir FileMediaSource en MediaPlayer','Mostrar video mediante widget','Reproducir hasta fin del medio','Evento de finalización','Retirar widget y restaurar control','Presentar instrucciones de limpieza'])
branch('letreros','Delimitación con dos letreros',['Abrir estación con E','Tomar letrero con R','Transportar y colocar en destino','Dos letreros colocados','Activar bFaseLetreroCompleta','Marcar área delimitada'],3,'Seguir guía al segundo destino',1)
linear('preparacion','Preparar recipiente y herramienta',['Delimitación completada','Tomar tacho cortopunzante','Transportar a punto del incidente','Colocar y activar bTachoColocado','Notificar OnTachoColocado','Habilitar pinza y guía','Tomar pinza con R'])
branch('vidrio','Recoger y depositar cada fragmento',['Pinza tomada y pieza seleccionada','R oculta pieza original y colisión','Mostrar fragmento en pinza','Mirar tacho y depositar con R','Ocultar representación e incrementar','Tres depósitos completados','Marcar paso y habilitar toallas'],5,'Volver a recoger otra pieza',1)
branch('absorcion','Absorción y recogida del papel',['Tomar toallas después del vidrio','Aplicar una hoja con R','Tres hojas aplicadas','Cubrir mancha y retirar líquido','Recoger papel utilizado con R','Depositar en recipiente previsto','Marcar área limpiada'],2,'Aplicar siguiente hoja',1)
branch('residuos','Disposición y fin del recorrido',['Tomar tacho del incidente','Llegar al cuarto de desechos','Leer tapas y seleccionar con R','Contenedor aceptado por la lógica','Retirar objeto y limpiar transporte','Presentar finalización'],3,'Rechazo de selección\nConservar transporte',2)
linear('interfaces','Ciclo de una interfaz modal',['Crear instancia del widget','Añadir y conservar referencia','Configurar foco cursor y entrada','Mostrar texto voz y botón','Usuario continúa o termina evento','RemoveFromParent','Restaurar control y retirar bloqueos'])
linear('pausa','Pausa ajustes y regreso',['Acción de pausa','Mostrar WD_Pausa','Elegir ajustes','Configurar WB_Ajustes','Aplicar y guardar GameUserSettings','Regresar al menú de pausa','Reanudar y recuperar entrada'])
linear('materiales','De origen a superficie visible',['Modelo FBX o GLB y sus imágenes','Importación de malla y texturas','Texturas nativas con ajustes','Material conecta canales y valores','Instancia modifica parámetros','Ranuras asignan materiales a malla','Renderiza según luz y plataforma'])
branch('vr','Adaptación opcional a visor',['WorldSubsystem crea runtime','Visor conectado habilitado y sin nohmd','Configurar cámara y seguimiento','Traducir mandos a acciones E R P','Presentar UMG en panel del mundo','Modal usa punteros\nJuego usa locomoción'],1,'Mantener recorrido de escritorio')
linear('empaquetado','De proyecto a distribución',['Conservar fuente y objetos Git LFS','Compilar módulos y Blueprints','Seleccionar plataforma y mapas','Cocinar recursos y referencias','Incluir audio textos y Movies','Pak IoStore y compresión configurada','Ejecutar distribución en destino','Comprobar recorrido completo'])
branch('npc','Patrulla ambiental entre puntos',['Inicializar referencia de destino','Actualizar desplazamiento en Tick','Llegó al punto actual','Alternar PuntoA y PuntoB','Continuar actualización'],2,'Continuar hacia destino',1)

def font(size,bold=False):return ImageFont.truetype(str(BOLD if bold else FONT),size)

def lines_for(text,max_width,draw,f):
    out=[]
    for para in text.split('\n'):
        words=para.split();line=''
        for w in words:
            trial=(line+' '+w).strip()
            if draw.textlength(trial,font=f)>max_width and line:out.append(line);line=w
            else:line=trial
        out.append(line)
    return out

def render(key,data):
    if key=='arquitectura':return render_architecture()
    hasbranch=any(n[3]==2 for n in data['nodes'])
    W=1840 if hasbranch else 1420
    bh=138; gap=55; top=50; maxrow=max(n[4] for n in data['nodes'])
    H=top+(maxrow+1)*(bh+gap)+35
    im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
    bw=790 if hasbranch else 1080
    centers={};boxes={}
    for ident,text,kind,col,row in data['nodes']:
        cx=(490 if col==1 else 1440) if hasbranch else W//2
        cy=top+row*(bh+gap)+bh//2
        actualbw=bw if col==1 else 630
        box=(cx-actualbw//2,cy-bh//2,cx+actualbw//2,cy+bh//2)
        centers[ident]=(cx,cy);boxes[ident]=box
    # Edges first so outlines remain crisp.
    for a,b,label in data['edges']:
        x1,y1=centers[a];x2,y2=centers[b];ba=boxes[a];bb=boxes[b]
        if a=='no':
            pts=[(x1,ba[3]),(x1,ba[3]+20),(W-32,ba[3]+20),(W-32,bb[1]-24),(x2,bb[1]-24),(x2,bb[1])]
        elif x1==x2:pts=[(x1,ba[3]),(x2,bb[1])]
        else:pts=[(ba[2],y1),(bb[0],y2)]
        d.line(pts,fill='#4a6070',width=5)
        px,py=pts[-2];ex,ey=pts[-1]
        if ey>py:d.polygon([(ex,ey),(ex-12,ey-20),(ex+12,ey-20)],fill='#4a6070')
        elif ex>px:d.polygon([(ex,ey),(ex-20,ey-12),(ex-20,ey+12)],fill='#4a6070')
        if label:
            lx,ly=((ba[2]+35,y1-38) if x1!=x2 and a!='no' else (x1+15,(ba[3]+bb[1])//2-20))
            if a=='no':lx,ly=W-205,ba[3]+22
            d.text((lx,ly),label,font=font(29),fill='#294455')
    for ident,text,kind,col,row in data['nodes']:
        box=boxes[ident];cx,cy=centers[ident]
        fill='#e9f2f5' if kind=='box' else '#fff3d8'
        if ident=='no':fill='#fbe9e7'
        if kind=='decision':
            x0,y0,x3,y3=box;cut=44
            d.polygon([(x0+cut,y0),(x3-cut,y0),(x3,cy),(x3-cut,y3),(x0+cut,y3),(x0,cy)],fill=fill,outline='#314c5f',width=4)
        else:d.rounded_rectangle(box,radius=19,fill=fill,outline='#314c5f',width=4)
        f=font(34,True);ls=lines_for(text,box[2]-box[0]-75,d,f)
        if len(ls)>3:f=font(29,True);ls=lines_for(text,box[2]-box[0]-60,d,f)
        yy=cy-len(ls)*41/2
        for line in ls:
            tw=d.textlength(line,font=f);d.text((cx-tw/2,yy),line,font=f,fill='#142d3e');yy+=41
    im.save(OUT/(key+'.png'))
    # Retain Mermaid sources for editing the semantic flow.
    s=['flowchart TD']
    for ident,txt,kind,_,_ in data['nodes']:
        txt=txt.replace('\n','<br/>').replace('"',"'")
        s.append(f'    N{ident}'+('{"'+txt+'"}' if kind=='decision' else '["'+txt+'"]'))
    for a,b,label in data['edges']:s.append(f'    N{a} -->'+(f'|{label}|' if label else '')+f' N{b}')
    (OUT/(key+'.mmd')).write_text('\n'.join(s),encoding='utf-8')
    return im.size

def render_architecture():
    im=Image.new('RGB',(1800,1350),'white');d=ImageDraw.Draw(im)
    nodes={
      'config':(900,110,790,145,'Configuración y mapas\nArranque y entorno'),
      'game':(900,350,790,145,'GameMode y PlayerController\nClases de juego y entrada'),
      'char':(680,610,790,145,'Personaje principal\nInteracción y progreso'),
      'vr':(1470,610,540,145,'C++ opcional de VR\nVisor y mandos'),
      'actors':(480,920,740,145,'Actores interactivos\nEPP puertas objetos y destinos'),
      'ui':(1330,920,740,145,'Interfaces UMG y multimedia\nInstrucciones y resultados'),
      'assets':(900,1210,1020,145,'Recursos del contenido\nModelos texturas materiales audio y video')}
    def arrow(points,label='',lp=None):
        d.line(points,fill='#4a6070',width=5)
        x,y=points[-1];px,py=points[-2]
        if y>py:tip=[(x,y),(x-12,y-21),(x+12,y-21)]
        elif y<py:tip=[(x,y),(x-12,y+21),(x+12,y+21)]
        elif x>px:tip=[(x,y),(x-21,y-12),(x-21,y+12)]
        else:tip=[(x,y),(x+21,y-12),(x+21,y+12)]
        d.polygon(tip,fill='#4a6070')
        if lp:d.text(lp,label,font=font(26),fill='#294455')
    arrow([(900,183),(900,277)])
    arrow([(900,423),(900,485),(680,485),(680,537)])
    arrow([(680,683),(680,760),(480,760),(480,847)],'consulta y modifica',(150,773))
    arrow([(900,683),(900,755),(1330,755),(1330,847)],'presenta feedback',(1355,785))
    arrow([(1200,610),(1075,610)],'adapta',(1080,565))
    arrow([(1470,683),(1470,847)])
    arrow([(680,1137),(680,993)],'asigna',(695,1050))
    arrow([(1200,1137),(1200,993)],'asigna',(1210,1050))
    for k,(x,y,w,h,txt) in nodes.items():
        d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),radius=18,fill='#fff3d8' if k=='vr' else '#e9f2f5',outline='#314c5f',width=4)
        ls=lines_for(txt,w-60,d,font(32,True));yy=y-len(ls)*40/2
        for s in ls:d.text((x-d.textlength(s,font=font(32,True))/2,yy),s,font=font(32,True),fill='#142d3e');yy+=40
    im.save(OUT/'arquitectura.png')
    (OUT/'arquitectura.mmd').write_text('''flowchart TD
    Config[Configuración y mapas] --> Game[GameMode y PlayerController]
    Game --> Char[Personaje principal]
    Char -->|consulta y modifica| Actors[Actores interactivos]
    Char -->|presenta feedback| UI[UMG y multimedia]
    VR[C++ opcional de VR] -->|adapta| Char
    VR --> UI
    Assets[Modelos texturas materiales audio y video] --> Actors
    Assets --> UI
''',encoding='utf-8')
    return im.size

if __name__=='__main__':
    sizes={k:render(k,v) for k,v in DIAGRAMS.items()}
    (OUT/'indice.json').write_text(json.dumps({k:{'title':v['title'],'size':sizes[k]} for k,v in DIAGRAMS.items()},ensure_ascii=False,indent=2),encoding='utf-8')
    print('DIAGRAMAS',len(sizes))
