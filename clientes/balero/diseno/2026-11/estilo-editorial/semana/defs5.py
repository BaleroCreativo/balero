from defs4 import *

# ============ F · CHECKLIST CIERRE DE AÑO (sáb 5) ============
items=['Contesta los mensajes pendientes','Un responsable por cada lead','Mensaje de ausencia listo','Anota por qué se perdieron','Fecha para retomar en enero']
def check_rows():
    h=''
    for i,t in enumerate(items):
        top=600+i*128
        h+=row3(top,str(i+1),t,112,fs=36,bg='#FFF6CF' if i==4 else '#fff')
    return h
checklist=[
 (NODOTS+chip('CIERRE DE AÑO')+title('Checklist de','seguimiento '+hl('2026.'),84)+check_rows(), foot('Marca lo que ya tienes listo')),
]

# ============ G · AVISO DEL BLOG (jue 3) ============
blogaviso=[
 (NODOTS+solid(1,'#B9A3E8')+chip('NUEVO EN EL BLOG')+big('ERRORES DE',270,100)+serif('<span style="background:#FFD23F;padding:0 20px">seguimiento.</span>',390,100)+sietecircs()+
  serif('Siete errores de proceso y cómo corregirlos.',1090,54), foot('Léelo en balerocreativo.com')),
]

ALL5={'cierre':checklist,'blogaviso':blogaviso}
if __name__=='__main__':
    for k,v in ALL5.items(): print(k,build(k,v))
