import math,random
from lib import *
random.seed(7)
def escena(v,papel,fotos=()):
    X,Y,z=papel  # esquina del papel y zoom
    P=lambda x,y:(X+x*z,Y+y*z)
    trazo=lambda pts,paso=10: arrastra([P(*q) for q in pts],paso)
    def pincel(px,dur,op,c=None):
        v.tool(0); v.grosor(px); v.barra(1,dur); v.barra(2,op)
        if c: v.hexa(c)
    def nombre(n):
        y=v.y+52+400+20
        x=v.x+v.w-240+110
        e(400); p(x,y); e(60)
        for _ in 0,1: o('pulsa'); e(25); o('suelta'); e(25)
        e(500); k('ctrl-a'); t(n); k('ret'); e(200)
    def macizo(pts,c):
        # contorno con el pincel, y dentro el cubo
        pincel(6,1,1,c)
        trazo([q for a,b in zip(pts,pts[1:]) for q in [(a[0]+(b[0]-a[0])*i/6,a[1]+(b[1]-a[1])*i/6) for i in range(6)]]+[pts[-1]],8)
        for a in [(pts[-1],(1290,796)),((1290,796),(4,796)),((4,796),pts[0])]:
            trazo([(a[0][0]+(a[1][0]-a[0][0])*i/20,a[0][1]+(a[1][1]-a[0][1])*i/20) for i in range(21)],6)
        v.tool(3); clic(*P(640,770)); e(200)
    # el cielo
    v.tool(3); v.barra(0,.9); v.hexa('0b1030'); clic(*P(640,400)); e(200)
    for y,c,op in [(330,'312e81',.7),(450,'7c3aed',.55),(545,'db2777',.6),(610,'f59e0b',.75)]:
        pincel(400,0,op,c); trazo([(x,y) for x in range(-170,1440,60)],8)
    v.tool(3); v.barra(0,.25)
    # la luna y su resplandor
    pincel(400,0,.35,'fde68a'); clic(*P(980,170))
    v.tool(6); v.interruptor(2); v.hexa('fef3c7'); trazo([(925,115),(980,170),(1035,225)])
    if 'cielo' in fotos: foto('e1')
    # estrellas
    v.capa(0); nombre('Estrellas')
    for px,n in [(3,34),(5,12)]:
        pincel(px,.8,.9,'ffffff')
        for _ in range(n):
            x,y=random.randint(20,1260),int(random.random()**1.4*380)+12
            if math.hypot(x-980,y-170)>95: clic(*P(x,y))
    # montes
    v.capa(0); nombre('Montes')
    macizo([(4,520),(90,440),(150,480),(260,350),(330,420),(400,390),(520,520),(640,430),(730,490),(860,380),(960,470),(1060,420),(1180,510),(1290,450)],'3b2f8f')
    macizo([(4,600),(120,540),(230,590),(380,500),(500,580),(620,560),(760,610),(900,540),(1010,600),(1130,530),(1290,600)],'211d5c')
    if 'montes' in fotos: foto('e2')
    # el lago
    v.capa(0); nombre('Lago')
    v.tool(5); v.interruptor(2); v.hexa('151a4a'); trazo([(0,660),(600,740),(1290,810)])
    pincel(9,.6,.8,'fde68a')
    for i,(a,b) in enumerate([(920,1040),(945,1010),(900,1060),(935,1025),(880,1050),(940,1080),(915,1035)]):
        y=676+i*17; trazo([(a,y),((a+b)/2,y+1),(b,y)])
    pincel(5,.6,.45,'818cf8')
    for _ in range(16):
        x,y=random.randint(30,1150),random.randint(672,790); w=random.randint(30,110); trazo([(x,y),(x+w/2,y+1),(x+w,y)])
    # pinos
    v.capa(0); nombre('Pinos')
    for x,s in [(40,1.5),(105,1.15),(165,1.35),(228,.9),(1085,.95),(1150,1.3),(1215,1.6),(1262,1.1)]:
        base=705; alto=150*s
        pincel(11,1,1,'070b20')
        pts=[(x,base-alto)]
        for i in range(1,15):
            d=(4+i*2.7)*s; y=base-alto+i*alto/15
            pts+=[(x-d,y+6),(x+d,y+3)]
        trazo(pts,8); trazo([(x,base-alto),(x,base-60),(x,base+12)])
    pincel(60,.7,1,'070b20'); trazo([(-20,725),(60,718),(150,722),(260,745)]); trazo([(1300,722),(1200,716),(1110,724),(1040,745)]); pincel(110,.7,1,'070b20'); trazo([(-20,770),(60,765),(130,785),(180,810)]); trazo([(1300,770),(1200,765),(1140,785),(1090,810)])
    if 'pinos' in fotos: foto('e3')
    # el avión de papel
    v.capa(0); nombre('Avion')
    def cara(pts,c,dentro):
        pincel(4,1,1,c); q=pts+[pts[0]]
        trazo([(a[0]+(b[0]-a[0])*i/8,a[1]+(b[1]-a[1])*i/8) for a,b in zip(q,q[1:]) for i in range(9)],6)
        v.tool(3); clic(*P(*dentro))
    cara([(640,190),(390,270),(480,305)],'ffffff',(500,265))
    cara([(640,190),(480,305),(500,370)],'94a3b8',(525,295))
    cara([(640,190),(515,318),(585,350)],'e2e8f0',(580,290))
    pincel(5,1,.7,'c7d2fe')
    f=lambda u:(130+u*250,470-190*u+70*math.sin(u*5.2))
    for i in range(9):
        a=i/9; trazo([f(a),f(a+.03),f(a+.055)])
    # la firma
    v.tool(7); v.hexa('c7d2fe'); v.barra(0,.21); clic(*P(560,768)); t('hecho con Pintura'); k('ctrl-ret'); k('ctrl-d'); e(300); v.tool(0)
    p(*P(700,60))
