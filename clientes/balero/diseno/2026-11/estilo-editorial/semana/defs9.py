from defs8 import *
def paso(n,col,N,l1,l2,expl,size=84,bt=880,right=None):
    right=(n%2==1) if right is None else right
    return (bg(n,col)+bignum(N,col,right).replace('font-size:600px','font-size:520px')+huge(l1+'<br>'+hl8(l2,col),600,size,tc(col),lh=1)+body8(expl,bt,col,42))
def cierre9(n,col,lab_,l1,l2,l3,body):
    ink = INK if col!=INK else Y
    box=(f'<div style="position:absolute;left:70px;top:1090px;background:{ink};color:{CR if ink==INK else INK};{P};font-size:40px;padding:26px 36px;transform:rotate(-2deg);border-radius:10px">Diagnóstico gratis de 15 minutos</div>')
    return bg(n,col)+lab(lab_,tc(col),150)+huge(l1+'<br>'+l2+'<br>'+hl8(l3,col),300,112,tc(col),lh=1)+body8(body,780,col)+box+body8('Escríbenos por mensaje directo.',1240,col,36)
# ---- Lun 7 · Meta Ads seguridad
meta7=[
 (bg(1,L)+lab('SEGURIDAD · META ADS',INK,150)+huge('TU CUENTA<br>DE META ADS<br>'+hl8('PROTEGIDA.',L),300,112,INK,lh=1)+body8('En 5 pasos que puedes revisar hoy mismo.',800,L,46)+arrowc(INK,Y),FOOT),
 (paso(2,INK,1,'DOS PASOS PARA','TODO EL EQUIPO.','Aunque alguien tenga tu contraseña, no le alcanza para entrar. Hazlo obligatorio para todo tu equipo, no solo para ti.',size=78),FOOT),
 (paso(3,Y,2,'TEN DOS','ADMINISTRADORES.','Si el único administrador pierde el acceso, recuperar la cuenta se complica. Suma a alguien de confianza que se quede a largo plazo.',size=76),FOOT),
 (paso(4,CR,3,'LIMPIA LOS','ACCESOS VIEJOS.','Revisa la lista de personas. Si una agencia o un freelancer ya no trabaja contigo, quítale el acceso hoy.',size=80),FOOT),
 (paso(5,L,4,'USA LLAVES DE','SEGURIDAD.','Es un dispositivo pequeño que conectas al iniciar sesión. Si puedes, registra dos: una contigo y una de respaldo.',size=80),FOOT),
 (paso(6,INK,5,'MANTÉN EL PAGO','AL DÍA.','Si un cobro falla, tu cuenta publicitaria puede quedar restringida y tus campañas detenidas.',size=80),FOOT),
 (cierre9(7,Y,'REVÍSALO ESTA SEMANA','PROTEGE LO','QUE YA','INVERTISTE.','Parte de esta lista viene de un checklist de Felipe Vergara.'),FOOT),
]
# ---- Mar 8 · 3 señales WhatsApp
senal=[
 (bg(1,Y)+lab('WHATSAPP EN DICIEMBRE',INK,150)+huge('3 SEÑALES<br>DE QUE TU<br>'+hl8('WHATSAPP',Y),300,120,INK,lh=1)+huge('<span style="font-size:.62em">TE ESTÁ COSTANDO VENTAS.</span>',740,92,INK,lh=1)+arrowc(INK,Y),FOOT),
 (paso(2,INK,1,'TARDAS EN','CONTESTAR.','Quien escribió por la mañana ya buscó a alguien más antes de que le respondas.',size=84),FOOT),
 (paso(3,L,2,'NADIE SABE','A QUIÉN LE TOCA.','Si cada persona del equipo asume que otra va a contestar, el mensaje se queda esperando.',size=80),FOOT),
 (paso(4,CR,3,'CONTESTAS,','SIN SIGUIENTE PASO.','Respondes «gracias por escribir» y la conversación muere ahí. Cada contacto necesita un siguiente paso anotado.',size=76),FOOT),
 (paso(5,Y,'!','ELIGE UNA','Y CORRÍGELA.','No intentes arreglar todo a la vez. Empieza por la señal que más reconoces esta semana.',size=84,right=True),FOOT),
 (cierre9(6,INK,'ANTES DEL 24','REVISA TU','WHATSAPP','HOY.','Si quieres que lo revisemos juntos, escríbenos.'),FOOT),
]
# ---- Mié 9 · Search Console IA
sc=[
 (bg(1,L)+lab('SEARCH CONSOLE',INK,150)+huge('GOOGLE YA<br>TE DICE CUÁNTOS<br>CLICS TE LLEGAN<br>'+hl8('DE LA IA.',L),270,92,INK,lh=1)+body8('Las respuestas de AI Overviews y AI Mode ya tienen su propio informe.',900,L,42)+arrowc(INK,Y),FOOT),
 (paso(2,INK,1,'QUÉ ES','ESTE INFORME.','Muestra datos de tu sitio en las respuestas de IA de Google Search: AI Overviews y AI Mode.',size=84),FOOT),
 (paso(3,Y,2,'QUÉ','MIDE.','Clics, impresiones y CTR. Puedes verlos por página, por país, por dispositivo y por fecha.',size=96),FOOT),
 (paso(4,CR,3,'SI NO','LO VES.','Suele pasar cuando tu sitio tiene pocas impresiones en funciones de IA. También revisa que no lo hayas excluido.',size=96),FOOT),
 (paso(5,L,4,'QUÉ HACER','CON ESTO.','Mira qué páginas reciben clics de la IA. Compara mes con mes y no saques conclusiones con pocos datos.',size=84),FOOT),
 (cierre9(6,INK,'MIDE CON TUS DATOS','ENTRA A TU','SEARCH CONSOLE','ESTA SEMANA.','Si no sabes por dónde empezar, te ayudamos a leerlo.'),FOOT),
]
# ---- Vie 11 · tarea canales
def tally(lab_):
    return f'<div style="border-top:5px solid {INK};padding:10px 0 9px;display:flex;justify-content:space-between;align-items:center;font:800 36px Poppins;color:{INK}"><span>{lab_}</span><span style="font-weight:400;opacity:.5;letter-spacing:.2em">| | | | | | | |</span></div>'
tarea11=[(bg(1,Y)+lab('TAREA DE LA SEMANA',INK,150)+huge('ANOTA DE DÓNDE<br>LLEGÓ CADA<br>'+hl8('CLIENTE.',Y),240,92,INK,lh=1)+
  body8('Una raya por cada cliente de este año. En unos minutos sabrás qué canal te trae más.',700,Y,42)+
  f'<div style="position:absolute;left:86px;top:850px;width:908px">{tally("Google")}{tally("Instagram o Facebook")}{tally("Recomendaciones")}{tally("WhatsApp directo")}{tally("No lo sé")}</div>'+
  body8('Si anotaste «no lo sé» muchas veces, ahí empieza tu tarea.',1262,Y,30),foot('Una raya por cliente'))]
# ---- Dom 13 · 52 semanas
s52=[
 (bg(1,L)+f'<div style="position:absolute;right:50px;top:170px;{P};font-size:520px;line-height:1;color:{Y}">52</div>'+lab('PLAN 2027',INK,150)+huge('BLACK FRIDAY<br>ES UNA<br>'+hl8('CAMPAÑA.',L),790,100,INK,lh=1)+body8('Tu negocio necesita un calendario de 52 semanas.',1170,L,42)+arrowc(INK,Y),FOOT),
 (paso(2,INK,1,'UNA CAMPAÑA','NO ES UN PLAN.','Preparas Black Friday con esmero y el resto del año promocionas por impulso. No es falta de esfuerzo: es falta de guía.',size=76),FOOT),
 (bg(3,Y)+bignum(2,Y,True).replace('font-size:600px','font-size:520px')+huge('MAPEA TUS<br>'+hl8('52 SEMANAS.',Y),600,92,INK,lh=1)+body8('Antes de que empiece el año, decide:',830,Y,42)+rowsP(930,[('1','Qué ofreces cada semana'),('2','En qué formato'),('3','Con qué incentivo')],Y,42),FOOT),
 (paso(4,CR,3,'24 HORAS','O 72 HORAS.','Una oferta de un día activa a tus clientes con una sola decisión. Una de tres días deja espacio para anunciar, recordar y cerrar.',size=88),FOOT),
 (paso(5,L,4,'CAMBIA EL INCENTIVO,','NO EL PRECIO.','Puedes vender lo mismo todo el año variando los bonos de cada lanzamiento. Así evitas bajar el precio por impulso.',size=70),FOOT),
 (cierre9(6,INK,'IDEA DE VILMA NÚÑEZ','ARMA TU','CALENDARIO','2027.','Adaptado de su artículo sobre el calendario de promociones.'),FOOT),
]
ALL9={'meta7':meta7,'senal':senal,'sc':sc,'tarea11':tarea11,'s52':s52}
if __name__=='__main__':
    for k,v in ALL9.items(): print(k,build(k,v))
