from defs6 import *
P="font-family:Poppins;font-weight:800"
def lab(t,col='#151316',top=150): return f'<div style="position:absolute;left:86px;top:{top}px;{P};font-size:28px;letter-spacing:.2em;color:{col}">{t}</div>'
def huge(lines,top,size,col='#151316',lh=.92): return f'<div style="position:absolute;left:86px;top:{top}px;width:920px;{P};font-size:{size}px;line-height:{lh};color:{col};letter-spacing:-.02em">{lines}</div>'
def under(w,col): return f'<svg width="{w}" height="40" viewBox="0 0 {w} 40" style="display:block;margin-top:-6px"><path d="M4 28 C {w*0.25} 6, {w*0.5} 36, {w-6} 10" fill="none" stroke="{col}" stroke-width="14" stroke-linecap="round"/></svg>'
def arrowc(col='#151316',fg='#FFD23F'): return f'<div style="position:absolute;right:86px;bottom:150px;width:120px;height:120px;border-radius:50%;background:{col};color:{fg};{P};font-size:64px;line-height:114px;text-align:center">→</div>'
def sticker2(t,x,y,rot,bg='#B9A3E8'): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:260px;height:260px;border-radius:50%;background:{bg};{P};font-size:46px;line-height:1.05;text-align:center;display:flex;align-items:center;justify-content:center;transform:rotate({rot}deg);color:#151316">{t}</div>'
muestra=[
 (NODOTS+solid(1,'#FFD23F')+lab('PREPARA TU WHATSAPP')+
  huge('DICIEMBRE<br>NO<br>ESPERA.',290,168,lh=.95)+
  f'<div style="position:absolute;left:86px;top:960px">{under(560,"#151316")}</div>'.replace('top:960px','top:850px')+
  sticker2('24 · 25<br>31',640,840,8)+
  f'<div style="position:absolute;left:86px;bottom:160px;font:700 42px {SSf};color:#151316">4 cosas para dejar listas</div>'+arrowc(), FOOT),
 (NODOTS+dk(2,1)+
  f'<div style="position:absolute;left:60px;top:90px;{P};font-size:620px;line-height:1;color:#B9A3E8;opacity:.9">1</div>'+
  huge('UN MENSAJE<br>DE <span style="color:#FFD23F">AUSENCIA.</span>',640,112,'#F6F4EF')+
  f'<div style="position:absolute;left:86px;top:960px;width:880px;font:700 44px/1.25 {SSf};color:#F6F4EF">Si no vas a contestar un día, avisa cuándo vuelves.</div>'+
  f'<div style="position:absolute;left:86px;top:1120px;width:860px;background:#F6F4EF;color:#151316;border-radius:36px 36px 36px 8px;padding:30px 36px;font:700 38px/1.25 {SSf}">Hola, gracias por escribir. Estamos fuera del [día] al [día] y te contestamos el [día].</div>', FOOT),
 (NODOTS+solid(3,'#B9A3E8')+
  f'<div style="position:absolute;right:70px;top:80px;{P};font-size:620px;line-height:1;color:#FFD23F">2</div>'+
  huge('AVISA TU<br><span style="background:#151316;color:#FFD23F;padding:0 18px;display:inline-block;line-height:1.1;margin-top:14px">HORARIO.</span>',640,112,lh=1)+
  f'<div style="position:absolute;left:86px;top:950px;width:908px;{P};font-size:56px;line-height:1.7;color:#151316">'+
  '<div style="border-top:5px solid #151316">Bio de Instagram</div><div style="border-top:5px solid #151316">Ficha de Google</div><div style="border-top:5px solid #151316">WhatsApp Business</div></div>', FOOT),
]
ALL7={'muestra':muestra}
if __name__=='__main__':
    for k,v in ALL7.items(): print(k,build(k,v))
