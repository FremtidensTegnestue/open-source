"""Egne vektortavler. Funktionelle læsemodeller; ingen udførelsesdetaljer."""
from pathlib import Path
from html import escape
import json

OUT = Path(__file__).parent / 'figurer'
INK, WOOD, FIBRE, BLUE, RED = '#273c34', '#d8b985', '#e7dfbd', '#39738b', '#a94c3c'
STYLE = '''text{font-family:Arial,sans-serif;fill:#273c34;font-size:21px}
.small{font-size:17px}.big{font-size:30px;font-weight:bold}.micro{font-size:15px}
.cut{stroke:#273c34;stroke-width:2.3;fill:none;stroke-linejoin:round}
.edge{stroke:#273c34;stroke-width:1.15;fill:none;stroke-linejoin:round}
.guide{stroke:#7a847b;stroke-width:.7;fill:none}.dash{stroke-dasharray:5 5}
.seal{stroke:#a94c3c;stroke-width:2;fill:none}
.water{stroke:#39738b;stroke-width:2;fill:none;marker-end:url(#blue)}
.move{stroke:#a94c3c;stroke-width:2;fill:none;marker-end:url(#red)}'''
DEFS = f'''<defs><style>{STYLE}</style>
<marker id="blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10" fill="{BLUE}"/></marker>
<marker id="red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10" fill="{RED}"/></marker>
<pattern id="fibre" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M3 3l5 9m4-8l-2 10" stroke="#b3ad8e" stroke-width=".55"/></pattern>
<pattern id="wood" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M0 4h16M0 12h16" stroke="#b39567" stroke-width=".55"/></pattern></defs>'''

def text(x,y,s,cls='',anchor='start'):
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{escape(s)}</text>'

def line(x1,y1,x2,y2,cls='edge'):
    return f'<path d="M{x1} {y1}L{x2} {y2}" class="{cls}"/>'

def rect(x,y,w,h,fill='none',cls='edge',rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" class="{cls}" style="fill:{fill}"/>'

def poly(points,fill,cls='edge'):
    return f'<polygon points="'+ ' '.join(f'{x:.2f},{y:.2f}'for x,y in points)+f'" class="{cls}" style="fill:{fill}"/>'

def number(x,y,n):
    return f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="{INK}" stroke-width="1"/>'+text(x,y+6,str(n),'small','middle')

def save(name,title,body,viewbox='0 0 600 720'):
    (OUT/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title>{DEFS}{body}</svg>')

def iso(u,v,z): return (45+u+.55*v,410+.32*u-.24*v-z)

def box(u,v,z,w,d,h,fill=WOOD):
    a,b,c,e=iso(u,v,z),iso(u+w,v,z),iso(u+w,v,z+h),iso(u,v,z+h)
    return poly([iso(u,v+d,z+h),iso(u+w,v+d,z+h),c,e],'#eee5d4')+poly([b,iso(u+w,v+d,z),iso(u+w,v+d,z+h),c],'#c8c9b5')+poly([a,b,c,e],fill)

def fibre_patch(x,y,w,h): return rect(x,y,w,h,FIBRE)+rect(x,y,w,h,'url(#fibre)')

def wall(notes=True):
    # A graphical fan keeps every function exposed; no construction dimensions.
    s=box(0,0,0,106,8,260,'#e9e7dc')
    s+=box(65,0,0,14,26,260,WOOD)+box(157,0,0,14,26,260,WOOD)
    s+=box(130,0,0,106,2,260,'#b98e81')
    s+=box(195,0,0,106,57,260,FIBRE)
    s+=poly([iso(209,0,14),iso(287,0,14),iso(287,0,246),iso(209,0,246)],'url(#fibre)')
    s+=box(195,0,0,14,57,260,WOOD)+box(287,0,0,14,57,260,WOOD)
    s+=box(209,0,0,78,57,14,WOOD)+box(209,0,246,78,57,14,WOOD)
    s+=box(260,0,0,106,7,260,'#b1bdb0')
    s+=box(325,0,0,14,27,260,WOOD)+box(417,0,0,14,27,260,WOOD)
    for z in [60,200]:s+=box(325,29,z,106,14,14,WOOD)
    for u in [390,426,462]:s+=box(u,0,0,34,12,260,'#c5ad83')
    if not notes:return s
    for n,u in enumerate(range(0,391,65),1):
        x,y=iso(u+20,0,280);s+=number(x,y,n)
        a,b=iso(u+20,0,263),iso(u+20,0,259);s+=line(*a,*b,'guide')
    labels=['Beklædning','Installationsrum','Tæthedsplan','Skelet + isolering','Vindspærre','Facadehulrum','Regnskærm']
    for i,l in enumerate(labels):
        x=35 if i<4 else 322;y=600+(i if i<4 else i-4)*32
        s+=number(x,y-6,i+1)+text(x+24,y,l,'small')
    return s

def samples():
    s=text(30,38,'RÅVARE','small')+text(335,38,'BEARBEJDET FORM','small')
    names=['Træ','Halm','Hamp','Ålegræs']
    for i,name in enumerate(names):
        y=90+i*137;s+=text(30,y,name)
        if i==0:
            s+=rect(35,y+18,160,58,WOOD)+rect(35,y+18,160,58,'url(#wood)')
            s+=rect(340,y+18,190,58,FIBRE)+rect(340,y+18,190,58,'url(#fibre)')
        elif i==1:
            for j in range(9):s+=line(40+j*13,y+27,49+j*13,y+76)+line(40+j*13,y+47,47+j*13,y+46,'guide')
            s+=rect(340,y+18,190,58,FIBRE)+rect(340,y+18,190,58,'url(#fibre)')
        elif i==2:
            for j in range(8):s+=f'<path d="M{40+j*18} {y+76}Q{20+j*18} {y+44} {53+j*18} {y+21}" class="edge"/>'
            s+=rect(340,y+18,190,58,'#ded9c0')
            for j in range(8):s+=line(350+j*22,y+24,350+j*22,y+71,'guide')
        else:
            for j in range(7):s+=f'<path d="M{45+j*18} {y+73}Q{20+j*18} {y+38} {55+j*18} {y+20}" class="edge"/>'
            s+=rect(340,y+18,190,58,FIBRE,'edge',20)+rect(340,y+18,190,58,'url(#fibre)','edge',20)
        s+=line(240,y+44,305,y+44,'water')
    s+=line(30,650,570,650,'guide')+text(30,684,'Ler: mineralsk ledsager, ikke plantefiber.','small')
    return s

def sea_roles():
    s=''
    for i,t in enumerate(['Skjult i væggen','Fladen mod rummet','Bundtet mod vejret']):
        y=55+i*216;s+=number(33,y, i+1)+text(60,y+6,t)
        s+=rect(120,y+38,24,112,WOOD)+fibre_patch(144,y+38,250,112)
        if i==0:s+=rect(394,y+38,18,112,'#e4e6db')
        elif i==1:
            s+=f'<path d="M394 {y+38}Q447 {y+94} 394 {y+150}" class="cut"/>'
            s+=text(450,y+99,'Hørstof','small')
        else:
            s+=rect(440,y+38,82,112,FIBRE,'edge',36)+rect(440,y+38,82,112,'url(#fibre)','edge',36)
            s+=line(453,y+49,453,y+139,'guide')+line(477,y+40,477,y+148,'guide')+line(501,y+49,501,y+139,'guide')
            s+=line(394,y+93,433,y+93,'guide')
    return s

def thickness():
    s=text(30,45,'ÉT PRODUKT · ÉT HOMOGENT LAG','small')
    s+=fibre_patch(120,105,330,130)+line(480,105,480,235,'guide')
    s+=line(465,105,492,105,'guide')+line(465,235,492,235,'guide')
    s+=text(533,164,'180','big','middle')+text(533,194,'mm','small','middle')
    s+=text(300,357,'R = 0,180 / 0,036','big','middle')+text(300,401,'= 5,00 m²K/W','big','middle')
    s+=text(300,441,'Deklareret λD = 0,036 W/(m·K)','small','middle')
    s+=line(30,480,570,480,'guide')+text(30,518,'VÆGGEN HAR OGSÅ ANDRE VEJE','small')
    s+=fibre_patch(80,555,440,92)
    for x in [80,285,500]:s+=rect(x,555,20,92,WOOD)
    s+=line(170,540,170,662,'water')+line(295,540,295,662,'move')
    s+=text(80,699,'Lagets R er ikke væggens U.','small')
    return s

def air():
    s=text(30,40,'SAMME VÆG · TO TRANSPORTVEJE','small')
    for j,name in enumerate(['Diffusion gennem lagene','Luft gennem en utæthed']):
        y=90+j*220;s+=text(30,y,name)
        s+=rect(190,y+25,20,140,'#e8e4d7')+fibre_patch(210,y+25,200,140)+rect(410,y+25,13,140,'#afbaad')
        if j==0:
            s+=line(190,y+25,190,y+165,'seal')
            for z in [63,96,129]:s+=line(135,y+z,460,y+z,'water dash')
        else:
            s+=line(190,y+25,190,y+84,'seal')+line(190,y+113,190,y+165,'seal')
            s+=rect(155,y+87,90,14,'#e2e4dc')
            s+=f'<path d="M100 {y+108}H265Q350 {y+108} 390 {y+60}" class="water"/>'
    s+=text(30,570,'SAMMENHÆNGEN VED SAMLINGEN','small')
    s+=rect(130,600,345,45,'#dedccf')
    s+=f'<circle cx="300" cy="622" r="11" fill="#e2e4dc" stroke="{INK}" stroke-width="1.15"/>'
    s+=f'<path d="M150 622H282A18 18 0 0 1 318 622H455" class="seal"/>'
    s+=text(300,688,'Forbindelse, underlag og plads til hånden','small','middle')
    return s

def rain():
    s=text(30,40,'INDE','small')+text(470,40,'UDE','small')
    s+=rect(130,100,170,370,FIBRE)+rect(130,100,22,370,WOOD)+rect(298,100,12,370,'#aab7a7')
    s+=rect(355,100,25,300,WOOD)+rect(400,100,25,315,'#c5ad83')
    s+=line(310,420,365,432,'cut')+line(365,432,440,447,'cut')+line(440,447,440,467,'cut')
    s+=rect(130,471,190,80,'#d5d8d2')+line(130,470,300,470,'seal')
    s+=line(425,550,575,595,'edge')+line(90,585,130,585,'edge')
    s+=f'<path d="M455 150V335Q455 398 468 418" class="water"/>'
    s+=f'<path d="M343 260V401Q343 425 435 444L476 462" class="water"/>'
    s+=number(320,160,5)+number(345,350,6)+number(423,205,7)
    s+=line(425,437,528,395,'guide')+text(570,370,'Drypkant','small','end')
    s+=line(300,471,470,510,'guide')+text(570,533,'Adskillelse mod fugt','small','end')
    s+=text(30,638,'Vand følges helt ud af samlingen.')+text(30,678,'Tal 5-7 henviser til væggen på tavle 03.','small')
    return s

def laboratory():
    s=text(30,40,'TRE FORSØGSBELASTNINGER','small')
    for i,t in enumerate(['Oversvømmelse','Vedvarende vand','Meget høj RF']):
        x=35+i*190;s+=rect(x,85,160,130,'#f8f7ef')+fibre_patch(x+28,125,100,65)
        if i==0:s+=rect(x+2,100,156,112,'#39738b22')+line(x,100,x+160,100,'water')
        elif i==1:s+=rect(x+2,185,156,28,'#39738b33')+line(x+80,113,x+80,174,'water')
        else:
            for j in range(3):s+=f'<path d="M{x+32+j*45} 117q-14-12 0-23" class="water"/>'
        s+=text(x+80,249,t,'small','middle')
    s+=line(30,290,570,290,'guide')+text(30,315,'Frit tørrende prøve')
    s+=fibre_patch(65,370,160,85)
    for x in [90,160,220]:s+=line(x,360,x+10,335,'water')
    s+=text(30,500,'23 °C · ca. 45 % RF','small')
    s+=text(330,315,'Indbygget prøve')+rect(365,355,16,150,'#d7d7cd')+fibre_patch(381,355,110,150)+rect(491,355,16,150,'#d7d7cd')
    s+=line(435,350,435,330,'water')+text(300,550,'Færre åbne tørreflader','small')
    s+=text(30,633,'En laboratorietid er ikke en tørrefrist')+text(30,666,'for den lukkede konstruktion.')
    return s

def closing():
    s=''
    for i,(title,sub) in enumerate([('Levering','Hvad kom frem?'),('Beskyttelse','Hvad skete der undervejs?'),('Før lukning','Hvad ligger nu i væggen?')]):
        y=65+i*225;s+=number(35,y,i+1)+text(65,y+5,title)
        s+=rect(90,y+45,230,72,FIBRE)+rect(90,y+45,230,72,'url(#fibre)')
        if i==0:s+=rect(80,y+117,260,17,WOOD)+rect(100,y+134,40,15,WOOD)+rect(280,y+134,40,15,WOOD)
        elif i==1:s+=poly([(70,y+34),(205,y+2),(340,y+34)],'#c4cebf')+line(80,y+34,80,y+139)+line(330,y+34,330,y+139)
        else:s+=rect(90,y+42,20,115,WOOD)+rect(300,y+42,20,115,WOOD)+line(250,y+20,220,y+70,'move')+rect(245,y-2,55,35,'#eee')
        s+=text(355,y+70,'PARTI A','small')+text(355,y+100,'Sted · dato','small')+text(90,y+180,sub,'small')
    return s

def fire():
    s=''
    for i,(t,sub) in enumerate([('Materialet','Reaktion på brand'),('Beklædningen','Beskyttelse af det bagvedliggende'),('Bygningsdelen','Bæring og / eller adskillelse')]):
        y=50+i*220;s+=number(32,y,i+1)+text(63,y+6,t)+text(63,y+37,sub,'small')
        s+=fibre_patch(270,y+63,220,95)
        if i>0:s+=rect(245,y+63,25,95,'#dcddd3')
        if i==2:
            s+=rect(270,y+63,18,95,WOOD)+rect(472,y+63,18,95,WOOD)
            s+=rect(234,y+99,50,34,'#fff')+line(242,y+114,285,y+114,'move')
        for j in range(3):s+=f'<path d="M{135+j*27} {y+149}q-22-25 2-62q20 30 0 62" fill="#b56b4233" stroke="#a94c3c" stroke-width="1.1"/>'
        s+=line(203,y+116,235,y+116,'move')
    return s

def sound():
    s=text(30,38,'ÉT RUM','small')+rect(65,80,470,180,'none','cut')+rect(516,81,18,178,FIBRE)
    s+=f'<path d="M125 185L360 80L516 180" class="water"/>'
    s+=f'<path d="M516 180L398 222" class="water dash" opacity=".45"/>'
    s+=text(30,300,'Absorption og efterklang')+line(30,340,570,340,'guide')
    s+=text(30,380,'TO RUM','small')+rect(65,425,470,175,'none','cut')+rect(290,426,20,173,WOOD)
    s+=line(120,515,460,515,'water')
    s+=f'<path d="M115 470V415H450V470" class="move dash"/>'
    s+=text(30,650,'Direkte vej og flankevej')+text(30,687,'Lydisolering omfatter også samlingerne.','small')
    return s

def carbon():
    s=text(30,40,'KULSTOF I ET MATERIALE','small')
    s+=poly([(70,175),(125,80),(180,175)],'#b4c2a9')+rect(117,175,16,62,WOOD)
    s+=rect(300,115,100,115,WOOD)+rect(300,115,100,115,'url(#wood)')
    s+=line(185,164,280,164,'water')+text(345,270,'I bygningen','small','middle')
    s+=f'<path d="M412 165H535V90" class="water"/>'+text(545,60,'Senere forløb','small','end')
    s+=text(30,325,'REGNSKABETS FASER','small')
    for x,w,t,sub in [(30,160,'A','Før og under byggeri'),(190,160,'B','Brug og udskiftning'),(350,150,'C','Efter brug')]:
        s+=rect(x,365,w,100,'#e6e9df')+text(x+20,400,t,'big')+text(x+12,446,sub,'micro')
    s+=line(518,340,518,525,'guide dash')+rect(530,365,50,100,'none','edge dash')+text(555,416,'D','big','middle')
    s+=text(30,550,'Et negativt A1-A3 er ikke hele forløbet.')
    s+=text(30,594,'Samme funktion · samme periode','small')+text(30,627,'Produkt, mængde og kilde skal passe sammen.','small')+text(30,678,'Ingen klimatal er beregnet på denne tavle.','small')
    return s

def landscape():
    s=text(30,40,'RÅVAREN BLIVER TIL PÅ ET STED','small')
    for i in range(7):s+=line(45+i*24,220,53+i*24,120)+line(50+i*24,175,38+i*24,160,'guide')
    s+=text(35,270,'Marken')
    for i in range(3):
        x=365+i*60;s+=poly([(x,220),(x+23,120),(x+46,220)],'#becbb5')+rect(x+20,220,7,30,WOOD)
    s+=text(360,290,'Skoven')
    s+=line(165,320,245,410,'water')+line(435,320,355,410,'water')
    s+=rect(220,415,160,100,FIBRE)+text(300,457,'Forarbejdning','small','middle')+text(300,488,'+ øvrigt indhold','small','middle')
    s+=line(220,470,95,560,'water')+line(300,520,300,580,'water')+line(380,470,505,560,'water')
    s+=text(30,605,'Andre anvendelser','small')+text(300,615,'Byggevaren','small','middle')+text(570,605,'Øvrige strømme','small','end')
    s+=text(30,683,'Oprindelsen følger med leverancen.','small')
    return s

def screw():
    s=text(30,40,'FORSIDEN · ADGANG TIL SKRUERNE','small')
    for y in [135,300]:s+=rect(80,y,430,26,WOOD)
    for i in range(6):
        x=90+i*70;s+=rect(x,95,55,285,'#eadab9' if i==2 else '#c5ad83')
    for y in [148,313]:
        s+=f'<circle cx="257" cy="{y}" r="7" fill="#f4eee1" stroke="{INK}" stroke-width="1.2"/>'+line(253,y-4,261,y+4)
    s+=text(90,405,'Skruerne løsnes fra forsiden','small')
    s+=line(30,420,570,420,'guide')+text(30,461,'OVENFRA · UD AF FACADEPLANET','small')
    s+=rect(80,510,430,26,WOOD)
    for i in range(6):
        x=90+i*70;s+=rect(x,550,55,16,'none' if i==2 else '#c5ad83','guide dash' if i==2 else 'edge')
    s+=rect(230,642,55,16,'#eadab9')+line(257,577,257,627,'move')
    s+=text(327,610,'Vinkelret ud','small')+text(327,639,'Naboerne bliver','small')
    s+=text(30,701,'Montage og genmontage er to prøver.','small')
    return s

def quantity():
    s=text(30,40,'EN GEOMETRISK REGNEPRØVE','small')
    x,y,w,t=100,100,400,18
    s+=rect(x,y,w,w,WOOD,'cut')+fibre_patch(x+t,y+t,w-2*t,w-2*t)
    for joint_x in [x+t,x+w-t]:
        s+=line(joint_x,y,joint_x,y+t)+line(joint_x,y+w-t,joint_x,y+w)
    s+=line(x,y+420,x+w,y+420,'guide')+line(x,y+410,x,y+433,'guide')+line(x+w,y+410,x+w,y+433,'guide')+text(300,558,'1.000 mm','small','middle')
    s+=line(70,y,70,y+w,'guide')+text(60,315,'1 m','small','end')
    s+=text(30,603,'Træ 45 × 180 mm: 3,82 m','small')
    s+=text(30,638,'Isolering: ≈ 0,149 m³','small')
    s+=text(30,673,'Et helt fladelag: 1,00 m² før overlap','small')
    return s

DRAWINGS = [('01-proever.svg','Fire råvarer og bearbejdede former',samples),('02-laesoe.svg','Samme råvare i tre roller',sea_roles),('03-vaeggen.svg','Væggens syv funktionelle lag',wall),('04-tykkelsen.svg','Isoleringslagets deklarerede modstand',thickness),('05-luften.svg','Diffusion og luftlækage',air),('06-regnen.svg','Vandets vej ved facadens fod',rain),('07-forsoeget.svg','Forsøg og indbygning',laboratory),('08-lukningen.svg','Leverancen gennem byggeforløbet',closing),('09-branden.svg','Tre forskellige brandspørgsmål',fire),('10-lyden.svg','Lyd i et rum og mellem rum',sound),('11-kulstoffet.svg','Kulstof og livscyklusfaser',carbon),('12-landskabet.svg','Råvarens oprindelse og andre strømme',landscape),('13-skruen.svg','Et bræt løsnes fra sit underlag',screw),('14-maengden.svg','Mængder fra en geometrisk prøve',quantity)]

if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    save('00-omslag.svg','Væggen foldet ud i syv funktioner',wall(False),'25 115 560 455')
    for name,title,draw in DRAWINGS:save(name,title,draw())
    geometry={'unit':'m','status':'Geometrisk regneprøve, ikke statisk dimensioneret','width':1,'height':1,'timber_cross_section':[.045,.18],'members':[{'count':2,'length':1},{'count':2,'length':.91}],'timber_length':3.82,'timber_volume':.030942,'insulation_volume':.149058,'face_area_before_overlaps':1,'excluded':['Fastgørelser','Øvrige lag','Overlap','Indkøb og spild'],'thermal_reading_example':{'product':'Gutex Thermoflex','edition':'2026-08','lambda_D_W_mK':.036,'thickness_m':.180,'R_D_m2K_W':5,'scope':'Kun homogent lag, ikke væggens U-værdi'}}
    (OUT.parent/'geometri.json').write_text(json.dumps(geometry,ensure_ascii=False,indent=2)+'\n')
