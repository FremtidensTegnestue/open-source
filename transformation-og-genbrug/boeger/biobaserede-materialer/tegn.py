"""Egne arkitektoniske læsetavler, R05. Funktionelle principper, ikke udførelsesdetaljer."""
from pathlib import Path
from html import escape
import json

OUT=Path(__file__).parent/'figurer'
INK,WOOD,FIBRE,BLUE,RED='#293c34','#e5d9bb','#eeead9','#36758b','#ab5743'
STYLE='''text{font-family:Arial,sans-serif;fill:#293c34;font-size:21px}
.small{font-size:17px}.micro{font-size:15px}.big{font-size:29px;font-weight:bold}
.cut{stroke:#293c34;stroke-width:2.2;fill:none;stroke-linejoin:round}
.edge{stroke:#293c34;stroke-width:1.05;fill:none;stroke-linejoin:round}
.rear{stroke:#87938a;stroke-width:.65;fill:none;stroke-linejoin:round}
.guide{stroke:#8b948d;stroke-width:.65;fill:none}.dash{stroke-dasharray:4 5}
.section{stroke:#293c34;stroke-width:.8;fill:none;stroke-dasharray:9 3 1 3}
.hatch{stroke:#b1ae9d;stroke-width:.5;fill:none}
.seal{stroke:#ab5743;stroke-width:2;fill:none}
.flow{stroke:#36758b;stroke-width:2;fill:none;marker-end:url(#blue)}
.move{stroke:#ab5743;stroke-width:2;fill:none;marker-end:url(#red)}'''
DEFS=f'''<defs><style>{STYLE}</style>
<marker id="blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10" fill="{BLUE}"/></marker>
<marker id="red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10" fill="{RED}"/></marker>
<pattern id="fibre" width="23" height="26" patternUnits="userSpaceOnUse"><rect width="23" height="26" fill="{FIBRE}"/><path d="M3 4q6 6 5 15m5-15q-2 7 5 15m-5-4l-4 8" class="hatch"/></pattern>
<pattern id="timber" width="50" height="70" patternUnits="userSpaceOnUse"><rect width="50" height="70" fill="{WOOD}"/><path d="M8 0q-8 22 0 46l1 24M22 0q8 31 1 70M39 0q-6 41 3 70" class="hatch"/></pattern>
<pattern id="endgrain" width="28" height="24" patternUnits="userSpaceOnUse"><rect width="28" height="24" fill="{WOOD}"/><path d="M-9 24a20 20 0 0 1 40 0m-34 0a14 14 0 0 1 28 0m-21 0a7 7 0 0 1 14 0" class="hatch"/></pattern>
<pattern id="mineral" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#e4e6df"/><path d="M-3 12L12-3M9 15L15 9" class="hatch"/></pattern>
<pattern id="cloth" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="#f6f2e6"/><path d="M0 3h9M3 0v9" class="hatch"/></pattern>
<pattern id="ribbons" width="26" height="35" patternUnits="userSpaceOnUse"><rect width="26" height="35" fill="#e3dfc5"/><path d="M5-2q-8 15 0 40m5-40q9 20 1 40m10-40q-10 18 0 40" class="hatch"/></pattern></defs>'''

def text(x,y,value,cls='',anchor='start'):
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{escape(value)}</text>'
def line(x1,y1,x2,y2,cls='edge'):
    return f'<path d="M{x1} {y1}L{x2} {y2}" class="{cls}"/>'
def path(d,cls='edge',fill='none'):
    return f'<path d="{d}" class="{cls}" style="fill:{fill}"/>'
def rect(x,y,w,h,fill='none',cls='edge',rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}" style="fill:{fill}"/>'
def poly(points,fill,cls='edge'):
    return '<polygon points="'+' '.join(f'{x:.2f},{y:.2f}'for x,y in points)+f'" class="{cls}" style="fill:{fill}"/>'
def circle(x,y,radius,fill='none',cls='edge'):
    return f'<circle cx="{x}" cy="{y}" r="{radius}" class="{cls}" style="fill:{fill}"/>'
def group(body,x=0,y=0,scale=1):
    return f'<g transform="translate({x} {y}) scale({scale})">{body}</g>'
def number(x,y,value):
    return circle(x,y,13,'#faf9f3')+text(x,y+5,str(value),'small','middle')
def call(x,y,tx,ty,label,anchor='start'):
    width=len(label)*8.5
    left=tx-width if anchor=='end' else tx-width/2 if anchor=='middle' else tx
    right=left+width;end=left-8 if x<(left+right)/2 else right+8
    return path(f'M{x} {y}L{end} {ty+8}','guide')+circle(x,y,1.8,INK,'rear')+text(tx,ty,label,'small',anchor)
def dim(x1,y1,x2,y2,value,tx,ty,anchor='middle'):
    s=line(x1,y1,x2,y2,'guide')
    for x,y in [(x1,y1),(x2,y2)]:s+=line(x-4,y+5,x+4,y-5)
    return s+text(tx,ty,value,'small',anchor)
def p(x,depth,height):return x+.55*depth,-.33*depth-height

def box(x,depth,z,w,d,h,fill=WOOD,cls='edge'):
    """Visible front, right and top; all views share this affine projection."""
    a,b,c,e=p(x,depth,z),p(x+w,depth,z),p(x+w,depth,z+h),p(x,depth,z+h)
    return (poly([p(x,depth+d,z+h),p(x+w,depth+d,z+h),c,e],'#f4efe3',cls)
        +poly([b,p(x+w,depth+d,z),p(x+w,depth+d,z+h),c],'#c8ccbe',cls)
        +poly([a,b,c,e],fill,cls))
def person(x,y,size=1):
    s=circle(0,-62,7,'#f5f3e9','rear')+path('M-10-48Q0-53 10-48L8-20H-8Z','rear','#eeeee5')
    s+=path('M-6-20L-8 0M6-20L8 0M-10-46L-15-27M10-46L15-27','rear')
    return group(s,x,y,size)
def screwhead(x,y,radius=5):
    return circle(x,y,radius,'#faf7ed')+line(x-radius*.55,y-radius*.55,x+radius*.55,y+radius*.55)

def wall_components():
    """One opened reading model. Coordinates are illustrative, not project mm."""
    parts=[]
    def add(id,layer,x,depth,z,w,d,h,fill):
        parts.append(dict(id=id,layer=layer,x=x,depth=depth,z=z,w=w,d=d,h=h,fill=fill))
    for i,x in enumerate(range(0,267,45)):add(f'cladding-{i+1}',7,x,145,0,42,10,300,'url(#timber)')
    for i,x in enumerate([10,242]):add(f'counterbatten-{i+1}',6,x,108,0,15,24,300,'url(#timber)')
    for i,z in enumerate([50,230]):add(f'batten-{i+1}',6,0,132,z,267,13,16,'url(#timber)')
    add('wind',5,0,102,0,267,6,300,'#c8d0c2')
    for i,(x,h) in enumerate([(15,270),(141,125)]):add(f'fibre-{i+1}',4,x,37,15,111,65,h,'url(#fibre)')
    for i,x in enumerate([0,126,252]):add(f'stud-{i+1}',4,x,37,15 if i==1 else 0,15,65,270 if i==1 else 300,'url(#timber)')
    for name,z in [('bottom',0),('top',285)]:add(name,4,15,37,z,237,65,15,'url(#endgrain)')
    add('membrane',3,0,35,0,112,2,300,'#b89586')
    for i,x in enumerate([0,94]):add(f'service-{i+1}',2,x,10,0,14,25,300,'url(#timber)')
    add('lining',1,0,0,0,50,10,300,'#eeeae0')
    return parts

def wall_part():
    return ''.join(box(c['x'],c['depth'],c['z'],c['w'],c['d'],c['h'],c['fill']) for c in wall_components())

def wall():
    ox,oy,scale=85,360,.85
    s=text(30,35,'RUMFIGUR OG SNIT FRA SAMME LÆSEMODEL','small')+group(wall_part(),ox,oy,scale)
    for n,(x,d,z),(nx,ny) in [(1,(20,0,180),(45,220)),(2,(122,22,200),(45,170)),(3,(70,35,245),(45,120)),(4,(200,37,80),(535,320)),(5,(200,102,200),(535,220)),(6,(264,120,195),(535,160)),(7,(260,145,270),(535,100))]:
        ax,ay=p(x,d,z);s+=line(nx,ny,ox+ax*scale,oy+ay*scale,'guide')+circle(ox+ax*scale,oy+ay*scale,1.8,INK,'rear')+number(nx,ny,n)
    cut_height=120
    plane=[p(x,d,cut_height) for x,d in [(0,0),(267,0),(267,155),(0,155)]]
    s+=group(poly(plane,'none','section'),ox,oy,scale)
    s+=text(65,264,'A','small','end')+text(410,214,'A','small')
    s+=text(30,405,'VANDRET SNIT A–A · GENNEM DEN ÅBNEDE MODEL','small')
    s+=rect(130,440,267,13,'none','rear dash')
    for c in wall_components():
        if c['z']<cut_height<c['z']+c['h']:
            fill='url(#endgrain)' if c['fill'] in ['url(#timber)','url(#endgrain)'] else c['fill']
            s+=rect(130+c['x'],430+155-c['depth']-c['d'],c['w'],c['d'],fill,'edge' if c['layer'] in [3,5] else 'cut')
    for n,x,d in [(1,20,5),(2,122,22),(3,70,36),(4,200,70),(5,200,105),(6,200,120),(7,245,150)]:
        cy=608-n*28;cx=130+x;py=430+155-d
        s+=line(cx,py,525,cy,'guide')+circle(cx,py,1.8,INK,'rear')+number(525,cy,n)
    s+=text(85,444,'UDE','micro','end')+text(85,582,'INDE','micro','end')
    labels=['Beklædning','Installationsrum','Tæthedsplan','Skelet + isolering','Vindspærre','Facadehulrum','Regnskærm']
    for i,label in enumerate(labels):
        tx=30 if i<4 else 320;ty=624+26*(i if i<4 else i-4)
        s+=text(tx,ty,f'{i+1}  {label}','small')
    return s

def samples():
    s=text(30,35,'BIOLOGISK RÅVARE','small')+text(330,35,'EKSEMPLER PÅ FORMER','small')
    for i,name in enumerate(['Træ','Halm','Hamp','Ålegræs']):
        y=100+145*i;s+=text(30,y-12,name)
        if i==0:
            s+=group(box(0,0,0,140,38,45,'url(#timber)'),35,y+55)
            s+=group(box(0,0,0,175,38,38,'url(#fibre)'),345,y+54)
        elif i==1:
            for j in range(11):
                x=35+12*j;s+=path(f'M{x} {y+60}L{x+20} {y+2}')+line(x+11,y+29,x+19,y+32,'rear')
            s+=group(box(0,0,0,175,45,60,'url(#fibre)'),345,y+65)
            s+=path(f'M395 {y+65}V{y+5}l24.75-14.85M475 {y+65}V{y+5}l24.75-14.85','rear')
        elif i==2:
            for x in [55,100,145]:
                s+=path(f'M{x} {y+62}L{x+8} {y}M{x+4} {y+62}L{x+12} {y}')
                s+=path(f'M{x+6} {y+33}l-16-12m17 4l18-12','rear')
            s+=group(box(0,0,0,80,32,26,'url(#fibre)'),330,y+55)
            s+=group(box(0,0,0,92,32,55,'url(#mineral)'),455,y+65)
            s+=path(f'M244 {y+29}H300V{y-12}H455V{y+2}','flow')+line(300,y+29,322,y+29,'flow')
            s+=text(300,y+62,'Fibre','micro','end')+text(372,y-22,'Skæver','micro')
            s+=text(330,y+91,'Hampemåtte','small')+text(455,y+91,'Blok','small')+text(437,y+113,'Hamp + kalkmørtel','micro')
        else:
            for j in range(7):
                x=35+j*19;s+=path(f'M{x} {y+56}Q{x+35} {y+20} {x+5} {y-2}Q{x+52} {y+18} {x+4} {y+61}')
            s+=rect(345,y+1,170,64,'url(#ribbons)','edge',27)
            for x in [371,414,457,492]:s+=path(f'M{x} {y+4}q-10 24 0 58','rear')
        if i!=2:s+=line(244,y+29,305,y+29,'flow')+text(345,y+91,['Træfiberplade','Halm i balle','','Ålegræs i bundt'][i],'small')
    s+=text(30,666,'Se hele varens sammensætning og dokumenterede brug.','small')
    s+=text(30,701,'Ler er mineralsk, også når det bruges med plantefibre.','small')
    return s

def sea_roles():
    s=text(30,36,'SAMME RÅVARE · TRE PLACERINGER','small')
    s+=number(35,85,'A')+text(61,91,'Løst fyld i konstruktionen')
    body=box(0,60,0,230,7,100,'#d3d7c9')+box(14,5,10,200,52,80,'url(#ribbons)')
    body+=box(0,0,0,14,60,100,'url(#timber)')+box(216,0,0,14,60,100,'url(#timber)')+box(0,-10,0,68,8,100,'#eeeee4')
    s+=group(body,118,235)+number(35,294,'B')+text(61,300,'En polstret loftflade')
    s+=path('M115 358Q225 443 345 358L394.5 328.3Q274.5 413.3 164.5 328.3Z','edge','url(#ribbons)')
    s+=group(box(0,0,0,230,90,16,WOOD),115,358)
    s+=path('M115 358H345Q225 443 115 358Z','cut','url(#ribbons)')+call(225,382,565,365,'Ålegræs som fyld','end')
    s+=path('M115 358Q225 443 345 358V361Q225 446 115 361Z','edge','url(#cloth)')+call(228,403,445,409,'Hørstof','middle')
    s+=number(35,505,'C')+text(61,511,'Bundter mod vejret')
    s+=group(box(0,40,0,255,10,120,WOOD),115,655)
    for x in [125,207,289]:
        s+=rect(x,538,73,125,'url(#ribbons)','edge',30)
        for dy in [566,604,642]:s+=path(f'M{x+3} {dy}q33 10 67 0','rear')
        s+=path(f'M{x+22} 548Q{x+10} 600 {x+22} 653M{x+50} 548Q{x+62} 600 {x+50} 653','rear')
    s+=text(420,598,'Net af uld','small')+line(358,602,407,592,'guide')
    s+=text(30,703,'Tre anvendelser. Læsø-husets detaljer er ikke rekonstrueret.','micro')
    return s

def thickness():
    s=text(30,35,'ET HOMOGENT ISOLERINGSLAG','small')+rect(165,100,255,150,'url(#fibre)','cut')
    s+=text(80,85,'Varmere side','small')+text(500,85,'Koldere side','small','end')
    s+=line(80,174,500,174,'flow')+text(75,133,'Varme','small')
    s+=line(165,262,165,290,'guide')+line(420,262,420,290,'guide')+dim(165,278,420,278,'180 mm',292,312)
    s+='<text x="300" y="364" class="big" text-anchor="middle">R<tspan baseline-shift="sub" font-size="18">D</tspan><tspan baseline-shift="baseline"> = 0,180 / 0,036</tspan></text>'+text(300,405,'= 5,00 m²K/W','big','middle')
    s+='<text x="300" y="443" class="small" text-anchor="middle">Deklareret λ<tspan baseline-shift="sub" font-size="11">D</tspan><tspan baseline-shift="baseline"> = 0,036 W/(m·K)</tspan></text>'
    s+=text(30,508,'VANDRET SNIT · TRÆ OG ISOLERING ER TO VARMEVEJE','micro')+rect(165,548,255,112,'url(#fibre)','cut')
    s+=rect(165,607,255,35,'url(#endgrain)')+line(80,572,500,572,'flow')+line(80,625,500,625,'flow')
    s+=text(30,577,'Fibre','small')+text(30,630,'Træ','small')
    s+=text(30,701,'Pilene viser retning. Væggens samlede varmetab er ikke regnet.','micro')
    return s

def air():
    s=text(30,35,'VANDDAMP GENNEM MATERIALER','small')+text(30,62,'Forskel i vanddamptryk','micro')
    for i,top in enumerate([75,295]):
        s+=rect(408,top,12,125,'#c8d0c2','cut')
        if i==0:
            s+=rect(180,top,18,125,'#eeece3','cut')+rect(198,top,210,125,'url(#fibre)','cut')
            s+=line(198,top,198,top+125,'seal')
            for y in [top+35,top+70,top+104]:s+=line(130,y,470,y,'flow dash')
        else:
            s+=text(30,250,'LUFT IND GENNEM EN UTÆTHED','small')+text(30,277,'Forskel i lufttryk','micro')
            s+=rect(180,top,18,56,'#eeece3','cut')+rect(180,top+84,18,41,'#eeece3','cut')
            s+=rect(198,top,210,125,'url(#fibre)','')+path(f'M198 {top}V{top+56}M198 {top+84}V{top+125}H408V{top}H198','cut')
            s+=line(198,top,198,top+56,'seal')+line(198,top+84,198,top+125,'seal')
            s+=rect(120,top+62,155,14,'#e2e5dd')+path(f'M90 {top+80}H280Q350 {top+80} 390 {top+30}','flow')
    s+=text(30,470,'PRINCIP FOR TÆTNING · SET FORFRA','small')+rect(145,502,305,142,'#e1d0c4')
    s+=circle(296,572,40,'#bd7c66','seal')+circle(296,572,28,'#e1e5dc')
    s+=call(185,540,30,540,'Lufttæt lag')+call(330,582,550,610,'Tætning','end')+call(296,572,470,663,'Kabel','end')
    s+=text(30,682,'Pile viser valgte retninger, ikke målte fugtstrømme.','micro')+text(30,708,'Tætningen skal slutte til både kabel og lufttæt lag.','micro')
    return s

def rain():
    s=text(30,35,'AFSLUTNING VED FACADENS FOD','small')+text(80,78,'Inde','small')+text(476,78,'Ude','small')
    s+=rect(115,115,185,350,'url(#fibre)','cut')+rect(115,115,22,350,'url(#timber)')
    s+=rect(115,465,185,25,'url(#endgrain)','cut')+rect(115,490,185,2,'#b89586')+rect(115,492,200,160,'url(#mineral)','')+path('M115 652V492H315V652','cut')
    s+=rect(300,115,10,320,'#c8d0c2','cut')+rect(375,115,24,300,'url(#timber)','cut')+rect(343,115,17,279,WOOD,'rear dash')
    s+=path('M298 420V445L429 465V481','cut')+path('M312 415V442L433 462V494','flow')
    s+=path('M402 160V390Q402 425 438 450V507','flow')+path('M441 526q-13 18 0 23q14-5 0-23','edge','#bed1d4')
    s+=path('M414 442H326V240','flow dash')+line(278,165,305,165,'guide')+circle(305,165,1.8,INK,'rear')+number(265,165,5)+number(331,190,6)+number(390,165,7)
    s+=call(326,311,565,285,'Luft ind i','end')+text(565,310,'hulrummet','small','end')+call(429,476,560,465,'Fri drypkant','end')
    s+=call(205,491,555,588,'Adskillelse mod fugt','end')+path('M315 615H418L560 646','rear')+call(418,615,555,670,'Terræn','end')
    s+=text(30,691,'5–7 er de samme lagnumre som på vægtavlen.','small')
    return s

def laboratory():
    s=text(30,35,'TRE FORSØG · VAND ER IKKE DET SAMME SOM FUGTIG LUFT','micro')
    for i in range(3):
        x=30+193*i
        s+=rect(x+8,78,128,110,'#faf9f3','')+path(f'M{x+8} 78V190H{x+136}V78','edge')+rect(x+8,188,128,2,'#e4e6df')
        if i<2:
            s+=rect(x+25,118,90,70,'url(#fibre)')
            level=98 if i==0 else 170
            s+=rect(x+9,level,126,188-level,'#b5d1d650','')+line(x+9,level,x+135,level,'rear')
            if i==1:
                s+=rect(x+5,74,134,5,'#e4e6df')+line(x+79,178,x+79,140,'flow')
        else:
            s+=rect(x+26,87,92,70,'#f4f2e844','')+path(f'M{x+26} 87V157M{x+118} 157V87','edge')+rect(x+34,112,76,45,'url(#fibre)','')
            s+=path(f'M{x+34} 157V112H{x+110}V157','rear')+line(x+26,157,x+65,157)+line(x+79,157,x+118,157)+rect(x+23,83,98,4,'#e4e6df')
            s+=rect(x+9,174,126,14,'#b5d1d650','')+line(x+9,174,x+135,174,'rear')+line(x+72,169,x+72,146,'flow dash')
        title=['Oversvømmelse','Vand i bunden','Fugtig luft'][i]
        sub=['24 timer, så afdræning','Vand ved start · lukket','Over vand · perforeret bund'][i]
        s+=text(x+72,217,title,'small','middle')+text(x+72,242,sub,'micro','middle')
    s+=text(30,267,'EFTER','small')+text(30,290,'OVERSVØMMELSEN','small')+text(30,320,'Boks uden låg','small')
    s+=rect(66,353,178,94,'#f6f4ec','')+rect(80,371,150,77,'url(#fibre)')+path('M65 353V448H245V353','edge')
    for x in [113,200]:s+=line(x,371,x,335,'flow dash')
    s+=text(30,490,'23 °C · ca. 45 % RF','small')+text(329,290,'INDBYGGET LAG','small')
    block=box(0,75,0,130,7,170,'#c8d0c2')+box(12,10,0,106,62,138,'url(#fibre)')
    block+=box(0,10,0,12,65,170,WOOD)+box(118,10,0,12,65,170,WOOD)+box(0,0,0,130,8,72,'#e9e9df')
    s+=group(block,348,502)+text(329,530,'Andre udtørringsvilkår','small')+text(329,558,'Beklædning delvist fjernet','micro')+text(329,580,'i denne læsefigur.','micro')
    s+=text(30,626,'I væggen afhænger udtørringen')+text(30,657,'af lag, samlinger og omgivelser.')
    s+=text(30,703,'Ingen tørretid for væggen er beregnet.','small')
    return s

def closing():
    s=text(30,35,'FØLG LEVERANCEN · PARTI A','small')
    for i,label in enumerate(['Modtagekontrol','Under oplagring','Før lukning']):
        y=99+i*210;s+=number(35,y,i+1)+text(60,y+6,label)
        if i<2:
            body=box(0,0,0,230,70,14,WOOD)
            for x in [12,185]:body+=box(x,3,-18,26,62,18,WOOD)
            body+=box(12,4,14,200,60,56,'url(#fibre)')+rect(85,-64,48,28,'#faf8f0')+text(109,-44,'A','small','middle')
            s+=group(body,115,y+137 if i==1 else y+117)
            if i==1:
                s+=path(f'M98 {y+48}L257 {y+6}L418 {y+36}')+line(109,y+45,109,y+144,'rear')+line(406,y+35,406,y+128,'rear')
                s+=text(440,y+63,'Luft over','small')+text(440,y+87,'varen','small')
        else:
            body=box(0,52,0,210,6,120,'#c8d0c2')+box(15,0,0,180,50,104,'url(#fibre)')
            body+=box(0,0,0,15,50,120,WOOD)+box(195,0,0,15,50,120,WOOD)+box(-40,-25,0,44,5,120,'#eeece1')
            s+=group(body,155,y+148)+circle(261,y+84,14,'none','seal')+line(261,y+84,400,y+128,'guide')+text(410,y+128,'Resultat · sted','micro')+text(410,y+152,'Metode · dato','micro')
            s+=text(285,y+135,'A','small')
    s+=text(30,701,'Knyt kontrolpunkt og resultat til parti A.','small')
    return s

def flame(x,y,size=1):return group(path('M0 0Q-22-25 0-58Q23-23 0 0Z','seal','#d8b6a244'),x,y,size)

def fire():
    s=number(34,63,1)+text(60,70,'Materialets reaktion')+group(box(0,0,0,180,45,66,'url(#fibre)'),285,180)
    s+=flame(143,170)+flame(177,170,.8)+line(204,145,264,145,'move')
    s+=number(34,278,2)+text(60,285,'Beklædningens beskyttelse')
    body=box(0,23,0,180,45,85,'url(#fibre)')+poly([p(180,23,0),p(180,68,0),p(180,68,85),p(180,23,85)],'url(#fibre)')+box(0,0,0,180,23,85,'#e3e6df');s+=group(body,285,400)
    s+=line(492.5,343.5,492.5,418,'guide')+circle(492.5,343.5,1.8,INK,'rear')+text(492.5,442,'Beskyttet materiale','small','middle')
    s+=flame(143,388)+flame(177,388,.8)+line(204,363,264,363,'move')
    s+=number(34,487,3)+text(60,494,'Bygningsdelens brandmodstand')
    body=box(0,0,0,285,115,17,'#e6e7de')+box(178,0,17,21,115,112,'#c8d0c2')
    body+=box(156,0,17,22,115,112,'url(#fibre)')+box(143,0,17,13,115,112,'#e3e6df')
    s+=group(body,143,678)+flame(208,636,.67)+person(405,636,1.3)
    s+=rect(281,594,24,26,'#fbfaf4')+circle(293,607,8,'none','seal')
    s+=call(293,607,30,573,'El-dåse i beklædningen')
    s+=text(30,703,'Gennemføringer og samlinger hører med i dokumentationen.','micro')
    return s

def plan_room(x,y,w,h):return rect(x,y,w,h,'#f9f8f1','cut')+rect(x+10,y+10,w-20,h-20,'#f9f8f1')

def sound():
    s=text(30,35,'I RUMMET · ABSORPTION OG EFTERKLANG','small')+plan_room(70,82,460,210)+rect(506,103,14,160,'url(#fibre)')
    s+=circle(148,229,7,'#eef0e6','rear')+path('M130 243q18-12 36 0','rear')
    s+=path('M160 214L351.872727 92L506 190','flow')+path('M506 190L403 255.491639','flow dash')+line(506,190,518,190,'flow')
    s+=rect(91,105,48,18,'#e7e6db','rear')+rect(91,124,48,18,'#e7e6db','rear')+call(515,190,540,322,'Absorberende flade','end')+text(540,347,'En del optages','micro','end')+call(445,229,30,322,'En del reflekteres')
    s+=text(30,397,'MELLEM RUM · DIREKTE VEJ OG FLANKEVEJ','small')+plan_room(70,442,460,184)
    s+=rect(294,452,18,164,'url(#fibre)','cut')+rect(290,452,4,164,'#e4e6de')+rect(312,452,4,164,'#e4e6de')
    s+=circle(143,554,6,'#eef0e6','rear')+circle(453,554,6,'#eef0e6','rear')+line(163,550,428,550,'flow')
    s+=path('M163 550V447H434V497','move dash')+call(340,447,540,420,'Via tilstødende væg','end')
    s+=text(30,688,'Udvalgte lydveje. Fordeling og lydniveau er ikke beregnet.','small')
    return s

def tree(x,y,height=120):
    s=''
    for dx,dy in [(-32,.55),(27,.71),(-22,.81),(21,.93),(-43,.39),(41,.47)]:
        yy=-height*dy;s+=path(f'M0 {yy+23}L{dx} {yy}L{dx*1.2} {yy-20}','rear')+path(f'M{dx} {yy}L{dx*.6} {yy-24}','rear')
    s+=path(f'M-4 0L-3 {-height*.72}L0 {-height}L3 {-height*.72}L5 0Z','edge','#d9d7bf')
    return group(s,x,y)

def carbon():
    s=text(30,35,'FYSISK LAGER · MULIGE SENERE FORLØB','small')+tree(95,242,145)+text(30,270,'Vækst og optag','small')
    s+=text(52,77,'CO₂','small')+path('M60 93Q16 141 54 171','flow')
    piece=box(0,35,0,95,5,115,'#c8d0c2')+box(0,0,0,12,35,115,WOOD)+box(83,0,0,12,35,115,WOOD)+box(12,0,0,71,35,99,'url(#fibre)')
    s+=group(piece,265,240)+line(155,183,245,183,'flow')+text(313,270,'I bygningen','small','middle')
    s+=path('M386 183H438V140H460','flow')+path('M438 183V243H530','flow')
    s+=text(430,58,'Muligt','small')+text(430,79,'genbrug','small')+group(piece,470,220)
    s+=text(543,249,'CO₂','small')+text(450,280,'Frigivelse af CO₂','small','middle')+text(450,305,'fx ved forbrænding','micro','middle')
    s+=text(30,367,'REGNSKABETS MODULER','small')
    for x,w,letter,words in [(30,159,'A',['Fremstilling','og byggeri']),(189,159,'B',['Brug','og udskiftning']),(348,147,'C',['Efter','endt brug'])]:
        s+=line(x,400,x+w,400)+line(x,512,x+w,512,'rear')+text(x+10,441,letter,'big')
        for i,word in enumerate(words):s+=text(x+10,476+23*i,word,'small')
    s+=line(514,390,514,527,'guide dash')+text(551,441,'D','big','middle')+text(550,477,'Udenfor','micro','middle')+text(550,500,'systemet','micro','middle')
    s+=text(30,588,'Et negativt A1–A3 er begyndelsen af en læsning.')+text(30,635,'Fysisk lager og regnskab er forskellige beskrivelser.','small')
    s+=text(30,699,'Ingen mængder eller klimatal er beregnet her.','small')
    return s

def landscape():
    s=text(30,35,'HVOR KOMMER RÅVAREN FRA?','small')+poly([(25,259),(202,225),(315,274),(540,227),(573,320),(36,348)],'#f0efe1','rear')
    for i in range(8):
        y=252+11*i;s+=path(f'M33 {y}L211 {y-32}L297 {y+4}','hatch')
    for i in range(10):
        x=45+i*16;s+=path(f'M{x} {272-i*3}l5-38m-4 25l-6-6m8-6l6-6','rear')
    for x,y,h in [(370,260,128),(447,244,148),(512,262,114)]:s+=tree(x,y,h)
    s+=text(41,384,'Mark','small')+text(451,351,'Skov','small')+line(178,316,224,425,'flow')+line(405,300,372,424,'flow')
    s+=group(box(0,0,0,86,35,44,'url(#fibre)'),194,488)+group(box(0,0,0,94,28,27,'url(#timber)'),351,472)
    s+=path('M160 318L78 470V510','flow dash')+text(30,546,'Andre anvendelser','small')
    s+=line(238,502,238,528,'flow')+line(398,487,398,528,'flow')
    s+=text(310,569,'Undersøg for hver vare','small','middle')+text(310,599,'Bearbejdning · bestanddele · kilde','small','middle')
    for x,name in [(238,'Vare A'),(398,'Vare B')]:
        s+=line(x,612,x,636,'flow')+rect(x-62,646,124,34,'#eef0e7')+text(x,669,name,'small','middle')
    s+=text(310,708,'Hver vare får sit eget kildegrundlag.','small','middle')
    return s

def screw():
    s=text(30,35,'1 · SKRUERNE SKRUES FRI AF LÆGTERNE','small')
    front=''.join(rect(0,270-z-20,320,20,WOOD) for z in [65,205])
    for i in range(5):front+=rect(10+i*63,0,49,270,'#ead8b4' if i==2 else 'url(#timber)')
    for z in [75,215]:front+=screwhead(160.5,270-z,8)
    s+=group(front,190,65,.6)+call(286.3,98,540,247,'Synligt hoved','end')+text(30,275,'2 · BRÆTTET TRÆKKES UD','small')
    body=box(0,18,65,320,14,20,WOOD)+box(0,18,205,320,14,20,WOOD)
    for i in [0,1,3,4]:body+=box(10+i*63,0,0,49,18,270,'url(#timber)')
    # Move along the depth axis only, keeping x, z and the two fixing points.
    for z in [0,270]:
        a,b=p(136,0,z),p(136,-70,z);body+=line(*a,*b,'guide dash')
    body+=box(136,-70,0,49,18,270,'#ead8b4')
    for z in [75,215]:
        a,b=p(160.5,-5,z),p(160.5,-58,z);body+=line(*a,*b,'move')
    s+=group(body,139,515,.76)+text(437,465,'Lægterne','small')+text(437,488,'bliver','small')
    s+=text(30,572,'3 · UD OG IND, VINKELRET PÅ FACADEPLANET','small')+rect(102,600,320,20,WOOD,'cut')
    for i in [0,1,3,4]:s+=rect(112+i*63,620,49,18,'url(#endgrain)','cut')
    s+=rect(238,620,49,18,'none','guide dash')+rect(238,683,49,18,'#ead8b4','cut')
    s+=line(250,647,250,671,'move')+line(275,674,275,647,'flow')+text(326,674,'Sæt tilbage','small')+text(326,698,'og fastgør igen','small')
    return s

def quantity():
    s=text(30,35,'1 × 1 METER · DEN SAMME REGNEPRØVE','small')
    # 0.3 SVG units/mm preserves every physical dimension in the model view.
    # Paint rear-facing frame surfaces before the flush insulation front.
    body=box(0,0,0,13.5,54,300,'url(#timber)','cut')+box(13.5,0,0,273,54,13.5,'url(#endgrain)','cut')
    body+=box(13.5,0,13.5,273,54,273,'url(#fibre)')
    body+=box(286.5,0,0,13.5,54,300,'url(#timber)','cut')+box(13.5,0,286.5,273,54,13.5,'url(#endgrain)','cut')
    body+=poly([p(0,-36,0),p(300,-36,0),p(300,-36,300),p(0,-36,300)],'none','rear dash')
    s+=group(body,145,445)+dim(145,479,445,479,'1.000 mm',295,512)
    s+=rect(258,389,80,24,'#faf9f3','')+dim(158.5,421,431.5,421,'910 mm',298,408)
    s+=line(158.5,431.5,158.5,414,'guide')+line(431.5,431.5,431.5,414,'guide')
    s+=rect(194,279,80,24,'#faf9f3','')+dim(183,158.5,183,431.5,'910 mm',198,298,'start')
    s+=line(158.5,158.5,190,158.5,'guide')+line(158.5,431.5,190,431.5,'guide')
    s+=line(145,452,145,487,'guide')+line(445,452,445,487,'guide')+dim(108,145,108,445,'1.000 mm',98,303,'end')
    s+=line(115,145,140,145,'guide')+line(115,445,140,445,'guide')
    a,b=p(300,0,0),p(300,54,0);s+=line(a[0]+145,a[1]+454,b[0]+145,b[1]+454,'guide')+text(492,456,'180 mm','small')
    s+=call(432,206,540,117,'45 × 180 mm','end')+text(30,574,'m','big')+text(100,571,'Træ: 2 × 1,00 + 2 × 0,91 = 3,82 m','small')
    s+=text(30,631,'m²','big')+text(100,627,'Et helt fladelag: 1,00 m² før overlap','small')
    s+=text(30,687,'m³','big')+text(100,683,'Isolering: 0,91 × 0,91 × 0,18 ≈ 0,149 m³','small')
    return s

DRAWINGS=[('01-proever.svg','Fire råvarer og rumlige prøver',samples),('02-laesoe.svg','Tre placeringer af ålegræs',sea_roles),('03-vaeggen.svg','Samlet væg og registreret lagforløb',wall),('04-tykkelsen.svg','Samme varmeretning i to isoleringssnit',thickness),('05-luften.svg','To transportveje og tætning om et kabel',air),('06-regnen.svg','Vandets vej ud ved facadefoden',rain),('07-forsoeget.svg','Forsøgsprøve og indbygget materiale',laboratory),('08-lukningen.svg','Samme leverance gennem byggeforløbet',closing),('09-branden.svg','Prøve, beklædning og samlet bygningsdel',fire),('10-lyden.svg','Lydens vej i to arkitektoniske planer',sound),('11-kulstoffet.svg','Kulstoflager og separate beregningsmoduler',carbon),('12-landskabet.svg','Landskab, råvarestrømme og en konkret vare',landscape),('13-skruen.svg','Frigørelse og genmontage vinkelret på facaden',screw),('14-maengden.svg','Målsat rumlig regneprøve',quantity)]

def save(name,title,body,viewbox='0 0 600 720'):
    (OUT/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title>{DEFS}{body}</svg>')

if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    save('00-omslag.svg','Væggen åbnet, så materialerne kan læses',group(wall_part(),40,340,1.4),'25 -170 540 540')
    for filename,title,drawing in DRAWINGS:save(filename,title,drawing())
    geometry={'unit':'m','status':'Geometrisk regneprøve, ikke statisk dimensioneret','width':1,'height':1,'timber_cross_section':[.045,.18],'members':[{'count':2,'length':1},{'count':2,'length':.91}],'timber_length':3.82,'timber_volume':.030942,'insulation_volume':.149058,'face_area_before_overlaps':1,'excluded':['Fastgørelser','Øvrige lag','Overlap','Indkøb og spild'],'thermal_reading_example':{'product':'Gutex Thermoflex','edition':'2026-08','lambda_D_W_mK':.036,'thickness_m':.180,'R_D_m2K_W':5,'scope':'Kun homogent lag, ikke væggens U-værdi'}}
    (OUT.parent/'geometri.json').write_text(json.dumps(geometry,ensure_ascii=False,indent=2)+'\n')
