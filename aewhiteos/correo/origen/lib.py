import os
D=os.environ.get('SALIDA','.')  # adónde van las capturas
M={' ':'spc','.':'dot',':':'shift-dot','-':'slash',',':'comma'}
out=[]
def o(s): out.append(s)
def t(s):
    for c in s: o(f'sendkey {M.get(c,"shift-"+c.lower() if c.isupper() else c)}')
def k(s): o('sendkey '+s)
def e(n): o(f'espera {n}')
def foto(n): e(2500); o(f'screendump {D}/{n}.png -f png'); e(400)
def p(x,y): o(f'puntero {int(x)} {int(y)}')
def clic(x,y): p(x,y); e(40); o('pulsa'); e(40); o('suelta'); e(60)
def arrastra(pts,paso=12):
    p(*pts[0]); e(30); o('pulsa'); e(20)
    for q in pts[1:]: p(*q); e(paso)
    o('suelta'); e(40)
def abre(app='pintura'):
    e(1500); t('startx'); k('ret'); e(8000); k('ctrl-alt-t'); e(3500); t('startx '+app); k('ret'); e(4000)
def fin(): print('; '.join(out)+'; ')
class V:
    "La ventana, por la esquina de lo de dentro."
    def __init__(s,x=455,y=222,w=1178,h=761): s.x,s.y,s.w,s.h=x,y,w,h
    def tool(s,i): clic(s.x+28,s.y+78+i*40)
    def hexa(s,c):
        # (el cuadro de color mide 130 si la ventana es alta)
        clic(s.x+s.w-240+155,s.y+52+12+130+34+15); k('ctrl-a'); t(c); k('ret'); e(60)
    def barra(s,n,f): clic(s.x+188+n*122+round(104*f),s.y+34)
    def grosor(s,px,most=400): s.barra(0,((px-1)/(most-1))**.5)
    def interruptor(s,n): clic(s.x+188+n*122+14,s.y+26)
    def capa(s,b): clic(s.x+s.w-240+97+b*29,s.y+52+(24+260+356+14)//2+14)
    def lienzo(s): return (s.x+56,s.y+52,s.w-56-240,s.h-52-31)
