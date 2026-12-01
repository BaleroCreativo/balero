from defs5 import *
P="font-family:Poppins;font-weight:800"
# ---- Jue 3 · aviso blog: póster oscuro con 7 gigante
blog2=[
 (NODOTS+dk(1,0)+chip('NUEVO EN EL BLOG')+
  f'<div style="position:absolute;left:86px;top:290px;{P};font-size:92px;line-height:1.02;color:#F6F4EF">ERRORES DE<br><span style="color:#FFD23F">SEGUIMIENTO</span></div>'
  f'<div style="position:absolute;left:40px;top:520px;{P};font-size:860px;line-height:1;color:#B9A3E8;transform:rotate(-5deg);letter-spacing:-.04em">7</div>'
  '<div class="serif" style="position:absolute;left:560px;top:830px;width:430px;font-size:68px;line-height:1.05;color:#F6F4EF">errores de <span style="background:#FFD23F;color:#151316;padding:0 14px">proceso</span> y cómo corregirlos.</div>'
  f'<div style="position:absolute;left:560px;top:1120px;background:#FFD23F;color:#151316;{P};font-size:30px;letter-spacing:.1em;padding:16px 26px;border-radius:14px;transform:rotate(3deg)">LÉELO EN EL BLOG →</div>', FOOT),
]
# ---- Vie 4 · tarea: notas adhesivas sobre amarillo
def note(x,lab,rot,bg='#B9A3E8'):
    lines=''.join(f'<div style="position:absolute;left:28px;right:28px;top:{150+i*52}px;border-bottom:4px solid #151316;opacity:.75"></div>' for i in range(4))
    return (f'<div style="position:absolute;left:{x}px;top:790px;width:280px;height:340px;background:{bg};border:4px solid #151316;border-radius:10px;box-shadow:10px 12px 0 #151316;transform:rotate({rot}deg)">'
            f'<div style="position:absolute;left:50%;top:-26px;width:110px;height:44px;background:#F6F4EF;border:3px solid #151316;transform:translateX(-50%) rotate(-3deg)"></div>'
            f'<div style="position:absolute;left:24px;right:24px;top:40px;{P};font-size:34px;line-height:1.1;text-align:center">{lab}</div>{lines}</div>')
perd2=[
 (NODOTS+solid(1,'#FFD23F')+chip('TAREA DE LA SEMANA')+title('Anota por qué','se pierde cada '+'<span class="serif" style="font-size:1.25em;text-transform:none;font-weight:400;background:#151316;color:#FFD23F;padding:0 18px">lead.</span>',84)+
  body3('Una nota corta por cada lead perdido. En unas semanas el patrón se ve solo.',590)+
  note(86,'NO<br>CONTESTÓ',-3)+note(400,'PRECIO',2,'#fff')+note(714,'ELIGIÓ<br>A OTRO',-2)+
  body2('Si lo que más se repite es «no contestó», revisa tu cadencia de reintento.',1190,908), foot('Una raya por cada lead')),
]
# ---- Sáb 5 · checklist: hoja de libreta sobre lila
def sheet():
    h='<div style="position:absolute;left:100px;top:560px;width:880px;height:720px;background:#fff;border:4px solid #151316;border-radius:18px;box-shadow:12px 14px 0 #151316;transform:rotate(-1.5deg)">'
    h+=''.join(f'<div style="position:absolute;top:-20px;left:{70+i*100}px;width:30px;height:46px;border-radius:15px;background:#151316"></div>' for i in range(8))
    for i,t in enumerate(items):
        y=60+i*128; done=False
        h+=(f'<div style="position:absolute;left:44px;top:{y}px;width:64px;height:64px;border:5px solid #151316;border-radius:14px;background:{"#FFD23F" if done else "#fff"};{P};font-size:46px;line-height:56px;text-align:center">{"✓" if done else ""}</div>'
            f'<div style="position:absolute;left:136px;right:30px;top:{y+6}px;font:700 40px/1.15 {SSf};color:#151316">{t}</div>'
            f'<div style="position:absolute;left:36px;right:36px;top:{y+100}px;border-bottom:3px solid #cfc9dc"></div>')
    return h+'</div>'
cierre2=[
 (NODOTS+solid(1,'#B9A3E8')+chip('CIERRE DE AÑO')+title('Checklist de','seguimiento '+hl('2026.'),84)+sheet()+
  '<div style="position:absolute;left:760px;top:1240px;background:#FFD23F;border:4px solid #151316;border-radius:14px;padding:12px 24px;'+P+';font-size:30px;transform:rotate(4deg);box-shadow:6px 7px 0 #151316">¡MÁRCALOS!</div>', foot('Guárdala y márcala')),
]
ALL6={'blog2':blog2,'perd2':perd2,'cierre2':cierre2}
if __name__=='__main__':
    for k,v in ALL6.items(): print(k,build(k,v))
