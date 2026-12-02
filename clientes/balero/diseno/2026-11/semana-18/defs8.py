from defs7 import *
INK='#151316';Y='#FFD23F';L='#B9A3E8';CR='#F6F4EF'
def bg(n,col): return NODOTS+(dk(n,n-1) if col==INK else solid(n,col))
def tc(col): return CR if col==INK else INK
def hl8(w,col):
    if col==INK: return f'<span style="color:{Y}">{w}</span>'
    return f'<span style="background:{INK};color:{Y};padding:0 16px;display:inline-block;line-height:1.1;margin-top:10px">{w}</span>'
def bignum(N,col,right=False):
    c={INK:L,Y:L,L:Y,CR:Y}[col]
    pos='right:70px' if right else 'left:60px'
    return f'<div style="position:absolute;{pos};top:70px;{P};font-size:600px;line-height:1;color:{c}">{N}</div>'
def body8(t,top,col,fs=44,w=880): return f'<div style="position:absolute;left:86px;top:{top}px;width:{w}px;font:700 {fs}px/1.25 {SSf};color:{tc(col)}">{t}</div>'
def items(top,rows,col,fs=40):
    h=''
    for lab_,txt in rows:
        h+=f'<div style="border-top:5px solid {tc(col)};padding:14px 0 10px"><span style="font:800 24px Poppins;letter-spacing:.16em;opacity:.7">{lab_}</span><div style="font:700 {fs}px/1.2 {SSf}">{txt}</div></div>'
    return f'<div style="position:absolute;left:86px;top:{top}px;width:908px;color:{tc(col)}">{h}</div>'
def rowsP(top,rows,col,fs=40):
    h=''.join(f'<div style="border-top:5px solid {tc(col)};padding:10px 0;font:800 {fs}px Poppins">{a} <span style="font-weight:400;opacity:.55">{b}</span></div>' for a,b in rows)
    return f'<div style="position:absolute;left:86px;top:{top}px;width:908px;color:{tc(col)}">{h}</div>'
def cta(top):
    return (f'<div style="position:absolute;left:70px;top:{top}px;background:{Y};color:{INK};{P};font-size:40px;padding:26px 36px;transform:rotate(-2deg);border-radius:10px">Diagnóstico gratis de 15 minutos</div>'
            +body8('Escríbenos por mensaje directo.',top+150,INK).replace(f'color:{INK}',f'color:{CR}'))
dic8=[
 (muestra[0][0],FOOT),(muestra[1][0],FOOT),(muestra[2][0],FOOT),
 (bg(4,Y)+bignum(3,Y,True)+huge('DEJA<br>RESPUESTAS<br>'+hl8('GUARDADAS.',Y),560,88,INK,lh=1)+body8('Para las preguntas que más se repiten.',860,Y,40)+
  items(930,[('HORARIO','Atendemos de [hora] a [hora].'),('UBICACIÓN','Estamos en [colonia], [ciudad].'),('PRECIOS','Te paso la cotización con [dato].')],Y),foot('Ejemplos ilustrativos')),
 (bg(5,CR)+bignum(4,CR,True)+huge('QUIÉN CONTESTA<br>'+hl8('CADA DÍA.',CR),640,88,INK,lh=1)+body8('Anota un nombre por día, también en fines de semana.',840,CR,40)+
  rowsP(950,[('Lunes a viernes','__________'),('Sábado','__________'),('Domingo','__________'),('Festivos','__________')],CR,38),FOOT),
 (bg(6,INK)+lab('PREPÁRATE',CR,150)+huge('PREPARA TU<br>WHATSAPP<br>'+hl8('ANTES DEL 24.',INK),300,112,CR,lh=1)+
  body8('Y si quieres que lo revisemos juntos, escríbenos.',760,INK)+cta(960),FOOT),
]
def fuga8(n,col,N,l1,l2,expl,fix,bt=860):
    return (bg(n,col)+bignum(N,col,n%2==1).replace('font-size:600px','font-size:520px')+huge(l1+'<br>'+hl8(l2,col),600,80,tc(col),lh=1)+body8(expl,bt,col,42)+
            items(1090,[('CÓMO TAPARLA',fix)],col,40))
fugas8=[
 (bg(1,INK)+lab('NO TENER ESTRATEGIA',CR,150)+huge('LAS 4<br>FUGAS<br>'+hl8('SILENCIOSAS.',INK),300,130,CR,lh=1)+
  body8('Te cuestan clientes sin aparecer en ningún reporte.',860,INK)+arrowc(Y,INK),FOOT),
 (fuga8(2,Y,1,'ANUNCIOS A UNA<br>PÁGINA','SIN PREPARAR.','Pagas por que lleguen y se van sin escribirte.','Que la página cargue rápido y tenga un solo botón claro.',bt=900),FOOT),
 (fuga8(3,L,2,'MENSAJES','SIN RESPONDER.','Cada mensaje sin contestar es alguien que ya escribió.','Define un tiempo máximo de respuesta y una persona responsable.'),FOOT),
 (fuga8(4,CR,3,'UN PERFIL SIN','PRUEBA SOCIAL.','Quien te encuentra quiere ver que ya trabajaste con otros.','Muestra trabajos reales, reseñas y casos, con permiso de tus clientes.'),FOOT),
 (fuga8(5,INK,4,'CONTENIDO SIN<br>LLAMADA A LA','ACCIÓN.','Si no dices qué hacer después, la gente solo mira y sigue.','Una sola acción por publicación: escribir, guardar o agendar.',bt=900),FOOT),
 (bg(6,Y)+lab('ESTA SEMANA',INK,150)+huge('TAPA LA<br>PRIMERA<br>'+hl8('FUGA.',Y),300,130,INK,lh=1)+
  body8('Escoge la que más reconoces y corrígela antes de pensar en las demás.',860,Y)+
  f'<div style="position:absolute;left:70px;top:1090px;background:{INK};color:{Y};{P};font-size:40px;padding:26px 36px;transform:rotate(-2deg);border-radius:10px">Diagnóstico gratis de 15 minutos</div>'+
  body8('Escríbenos por mensaje directo.',1240,Y,36),FOOT),
]
errs8=['Tratar a todos los leads igual','Responder lento','Que nadie sea dueño del lead','Depender de un solo canal','Mensajes que solo piden cerrar','Rendirse tras un solo intento','No anotar por qué se pierde un lead']
siete8=[
 (bg(1,L)+f'<div style="position:absolute;right:20px;top:60px;{P};font-size:900px;line-height:1;color:{Y}">7</div>'+lab('SEGUIMIENTO DE LEADS',INK,150)+
  huge('ERRORES<br>DE '+hl8('PROCESO.',L),820,112,INK,lh=1)+body8('Ninguno requiere comprar una herramienta.',1100,L,42)+arrowc(INK,Y),FOOT),
 (bg(2,INK)+lab('MARCA LOS QUE HACES',CR,150)+huge('¿CUÁNTOS<br>'+hl8('RECONOCES?',INK),240,104,CR,lh=1)+
  ''.join(f'<div style="position:absolute;left:86px;top:{560+i*100}px;width:908px;border-top:4px solid {L};padding-top:16px;{P};font-size:40px;color:{CR}"><span style="color:{Y};margin-right:22px">{i+1}</span>{e}</div>' for i,e in enumerate(errs8)),FOOT),
 (bg(3,Y)+bignum(1,Y,True)+huge('QUE CADA LEAD<br>TENGA '+hl8('UN NOMBRE.',Y),640,84,INK,lh=1)+body8('Uno, no «el equipo». Si nadie es dueño, lo demás ni se puede medir.',860,Y,40)+
  rowsP(1030,[('Ana →','responsable: ______'),('Luis →','responsable: ______'),('Marta →','responsable: ______')],Y,40),foot('Ejemplo ilustrativo')),
 (bg(4,CR)+bignum('1-2',CR,False).replace('font-size:600px','font-size:420px')+huge('CORRIGE UNO<br>O '+hl8('DOS.',CR),640,104,INK,lh=1)+body8('Hazlo durante unas semanas, hasta que sea hábito. Después sigue con el siguiente.',880,CR,42)+
  rowsP(1060,[('AHORA','1 o 2 errores'),('DESPUÉS','el siguiente')],CR,44),FOOT),
 (bg(5,L)+bignum('3',L,True)+huge('PRUEBA<br>OTRO '+hl8('CANAL.',L),640,112,INK,lh=1)+body8('Si llevas 2 o 3 intentos sin respuesta por WhatsApp, prueba una vez por correo o con una llamada.',900,L,38)+
  rowsP(1050,[('Intento 1:','WhatsApp'),('Intento 2:','WhatsApp'),('Intento 3:','correo o llamada')],L,40),FOOT),
 (bg(6,INK)+lab('BALERO CREATIVO',CR,150)+huge('¿CUÁL VAS<br>A CORREGIR<br>'+hl8('PRIMERO?',INK),300,112,CR,lh=1)+
  body8('Los siete están explicados en el blog de balerocreativo.com.',760,INK)+cta(960),FOOT),
]
blog8=[(bg(1,Y)+lab('NUEVO EN EL BLOG',INK,150)+f'<div style="position:absolute;left:30px;top:150px;{P};font-size:900px;line-height:1;color:{L}">7</div>'+
  huge('ERRORES<br>DE SEGUIMIENTO.',760,104,INK,lh=1)+
  body8('Siete errores de proceso y cómo corregir cada uno.',1060,Y,42)+
  f'<div style="position:absolute;left:70px;top:1230px;background:{INK};color:{Y};{P};font-size:34px;padding:18px 30px;transform:rotate(-2deg);border-radius:10px">Léelo en balerocreativo.com →</div>',FOOT)]
perd8=[(bg(1,L)+lab('TAREA DE LA SEMANA',INK,150)+huge('ANOTA POR<br>QUÉ SE PIERDE<br>'+hl8('CADA LEAD.',L),240,92,INK,lh=1)+
  body8('Una nota corta por cada lead perdido. En unas semanas el patrón se ve solo.',700,L,42)+
  rowsP(900,[('NO CONTESTÓ','|  |  |  |  |  |  |'),('PRECIO','|  |  |  |  |  |  |'),('ELIGIÓ A OTRO','|  |  |  |  |  |  |')],L,44)+
  body8('Si lo que más se repite es «no contestó», revisa tu cadencia de reintento.',1180,L,36),foot('Una raya por cada lead'))]
cierre8_items=['Contesta los mensajes pendientes','Un responsable por cada lead','Mensaje de ausencia listo','Anota por qué se perdieron','Fecha para retomar en enero']
cierre8=[(bg(1,INK)+lab('CIERRE DE AÑO',CR,150)+huge('CHECKLIST<br>DE '+hl8('SEGUIMIENTO',INK)+'<br>2026.',240,100,CR,lh=1)+
  ''.join(f'<div style="position:absolute;left:86px;top:{690+i*112}px;width:908px;border-top:4px solid {L};padding-top:18px;{P};font-size:42px;color:{CR};display:flex;align-items:center;gap:26px"><span style="display:inline-block;width:56px;height:56px;border:5px solid {Y};border-radius:12px;flex:none"></span>{t}</div>' for i,t in enumerate(cierre8_items)),FOOT)]
ALL8={'dic8':dic8,'fugas8':fugas8,'siete8':siete8,'blog8':blog8,'perd8':perd8,'cierre8':cierre8}
if __name__=='__main__':
    for k,v in ALL8.items(): print(k,build(k,v))
