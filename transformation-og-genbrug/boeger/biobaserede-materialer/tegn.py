"""Egne arkitektoniske læsetavler, R11. Funktionelle principper, ikke udførelsesdetaljer."""
from pathlib import Path
from html import escape
import json
from math import sin, cos, pi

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
def call(x,y,tx,ty,label,anchor='start',radius=1.8):
    width=len(label)*8.5
    left=tx-width if anchor=='end' else tx-width/2 if anchor=='middle' else tx
    right=left+width;end=left-8 if x<(left+right)/2 else right+8
    return path(f'M{x} {y}L{end} {ty+8}','guide')+circle(x,y,radius,INK,'rear')+text(tx,ty,label,'small',anchor)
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
    # Neutral continuous entourage silhouette, with feet on the supplied floor line.
    d='M-4-103C-9-105-11-111-10-118C-9-126-1-129 5-125C10-123 11-117 9-113L12-110L8-108L7-101C14-97 17-88 17-78L20-57Q18-52 15-55L11-77L9-83L8-51L14-4L21-2V0H8L1-46L-4-3L1-2V0H-13L-12-5L-9-53L-12-80L-16-59Q-19-54-21-57L-17-84Q-14-98-4-103Z'
    return group(path(d,'','#829188'),x,y,size)

def insulation_rect(x,y,w,h,cls='cut'):
    """Conventional looped insulation symbol in a cut, not a botanical texture."""
    ident='ins-'+str(x)+'-'+str(y)+'-'+str(w)+'-'+str(h)
    s=f'<defs><clipPath id="{ident}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
    s+=rect(x,y,w,h,FIBRE,'')+f'<g clip-path="url(#{ident})">'
    step=min(36,w*.65)
    for side in [0,1]:
        yy=y-2*step;d=f'M{x if side==0 else x+w} {yy}'
        while yy<y+h+2*step:
            left,right=(x,x+w) if side==0 else (x+w,x)
            d+=f'C{left} {yy+step*.55} {right} {yy+step*.45} {right} {yy+step}'
            yy+=step;side=1-side
        s+=path(d,'rear')
    return s+'</g>'+rect(x,y,w,h,'none',cls)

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

def polygon_intersection(subject,clip):
    """Convex projected-face intersection; used only to determine actual occlusion."""
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    orient=1 if sum(clip[i][0]*clip[(i+1)%len(clip)][1]-clip[(i+1)%len(clip)][0]*clip[i][1] for i in range(len(clip)))>0 else -1
    out=subject
    for a,b in zip(clip,clip[1:]+clip[:1]):
        inp,out=out,[]
        if not inp:break
        prev=inp[-1];pv=orient*cross(a,b,prev)
        for cur in inp:
            cv=orient*cross(a,b,cur)
            if (cv>=-1e-8)!=(pv>=-1e-8):
                t=pv/(pv-cv);out.append((prev[0]+t*(cur[0]-prev[0]),prev[1]+t*(cur[1]-prev[1])))
            if cv>=-1e-8:out.append(cur)
            prev,pv=cur,cv
    area=abs(sum(out[i][0]*out[(i+1)%len(out)][1]-out[(i+1)%len(out)][0]*out[i][1] for i in range(len(out))))/2 if out else 0
    return out if area>1e-7 else []

def wall_part():
    # Every front/top/right face is clipped by surfaces that are geometrically nearer.
    # No painting-order shortcut; components and section coordinates remain unchanged.
    faces=[]
    for c in wall_components():
        x,d,z,w,dd,h=[c[k] for k in ['x','depth','z','w','d','h']]
        timber=c['layer'] in [2,6,7] or c['id'].startswith('stud') or c['id'] in ['top','bottom']
        horizontal=c['id'] in ['top','bottom'] or c['id'].startswith('batten-')
        for face,coords in [('front',[(x,d,z),(x+w,d,z),(x+w,d,z+h),(x,d,z+h)]),('right',[(x+w,d,z),(x+w,d+dd,z),(x+w,d+dd,z+h),(x+w,d,z+h)]),('top',[(x,d,z+h),(x+w,d,z+h),(x+w,d+dd,z+h),(x,d+dd,z+h)])]:
            if face=='front':depth=lambda u,v,D=d:.55*u-.33*v-1.4114*D
            elif face=='right':depth=lambda u,v,X=x+w:-2.016181818181818*u-.33*v+2.566181818181818*X
            else:depth=lambda u,v,Z=z+h:.55*u+3.946969696969697*v+4.276969696969697*Z
            fill=c['fill']
            if timber:fill='url(#endgrain)' if (horizontal and face=='right') or (not horizontal and face=='top') else WOOD if horizontal else 'url(#timber)'
            faces.append(dict(points=[p(*v) for v in coords],depth=depth,fill=fill,id=c['id']+'-'+face))
    s='';comparisons=0
    for i,f in enumerate(faces):
        clips=[]
        for j,g in enumerate(faces):
            if i==j:continue
            overlap=polygon_intersection(f['points'],g['points'])
            if not overlap:continue
            diffs=[g['depth'](*v)-f['depth'](*v) for v in overlap]
            assert not (min(diffs)<-1e-5 and max(diffs)>1e-5),(f['id'],g['id'],diffs)
            if sum(diffs)/len(diffs)>1e-5:clips.append((j,g['points']))
            comparisons+=1
        opens=''
        for j,points in clips:
            ident=f'visible-{i}-{j}'
            hole='M'+'L'.join(f'{x:.8f} {y:.8f}' for x,y in points)+'Z'
            s+=f'<defs><clipPath id="{ident}" clipPathUnits="userSpaceOnUse"><path d="M-100-500H600V200H-100Z{hole}" clip-rule="evenodd"/></clipPath></defs>'
            opens+=f'<g clip-path="url(#{ident})">'
        s+=opens+poly(f['points'],f['fill'])+'</g>'*len(clips)
    return s

def wall():
    ox,oy,scale=85,360,.85
    s=text(30,35,'RUMFIGUR OG SNIT FRA SAMME LÆSEMODEL','small')+group(wall_part(),ox,oy,scale)
    for n,(x,d,z),(nx,ny) in [(1,(20,0,180),(45,220)),(2,(50,22.5,200),(45,170)),(3,(70,35,245),(45,120)),(4,(200,37,80),(535,320)),(5,(200,102,200),(535,220)),(6,(267,126.5,195),(535,160)),(7,(260,145,270),(535,100))]:
        ax,ay=p(x,d,z)
        if n in [2,6]:
            pts=[p(50,10,200),p(50,35,200)] if n==2 else [p(267,108,195),p(267,145,195)]
            bracket=line(*pts[0],*pts[1],'edge')
            for bx,by in pts:bracket+=line(bx,by-4,bx,by+4,'edge')
            s+=group(bracket,ox,oy,scale)
        s+=line(nx,ny,ox+ax*scale,oy+ay*scale,'guide')+(circle(ox+ax*scale,oy+ay*scale,1.8,INK,'rear') if n not in [2,6] else '')+number(nx,ny,n)
    cut_height=120
    plane=[p(x,d,cut_height) for x,d in [(0,0),(267,0),(267,155),(0,155)]]
    s+=group(poly(plane,'none','section'),ox,oy,scale)
    s+=text(60,382,'INDE','micro')+text(465,77,'UDE','micro')
    s+=text(65,264,'A','small','end')+text(410,214,'A','small')
    s+=text(30,405,'VANDRET SNIT A–A · GENNEM DEN ÅBNEDE MODEL','small')
    s+=rect(130,440,267,13,'none','rear dash')
    for c in wall_components():
        if c['z']<cut_height<c['z']+c['h']:
            fill='url(#endgrain)' if c['fill'] in ['url(#timber)','url(#endgrain)'] else c['fill']
            if c['id'].startswith('fibre-'):
                s+=f'<g transform="translate({130+c["x"]+c["w"]} {430+155-c["depth"]-c["d"]}) rotate(90)">'+insulation_rect(0,0,c['d'],c['w'])+'</g>'
            else:s+=rect(130+c['x'],430+155-c['depth']-c['d'],c['w'],c['d'],fill,'edge' if c['layer'] in [3,5] else 'cut')
    for n,x,d in [(1,20,5),(2,30,22.5),(3,70,36),(4,200,70),(5,200,105),(6,200,120),(7,245,150)]:
        cy=608-n*28;cx=130+x;py=430+155-d
        s+=line(cx,py,525,cy,'guide')+circle(cx,py,1.8,INK,'rear')+number(525,cy,n)
    s+=text(85,444,'UDE','micro','end')+text(85,582,'INDE','micro','end')
    labels=['Beklædning','Installationsrum','Tæthedsplan','Skelet + isolering','Vindspærre','Facadehulrum','Regnskærm']
    for i,label in enumerate(labels):
        tx=30 if i<4 else 320;ty=624+26*(i if i<4 else i-4)
        s+=text(tx,ty,f'{i+1}  {label}','small')
    return s

def samples():
    """Recognisable specimens and named material forms, not section hatches.

    Fibres, straw, shives and eelgrass have their own explicit vector marks.
    The arrows associate a raw part with an example, not a full recipe.
    """
    s=text(30,35,'RÅVARER','small')+text(330,35,'EKSEMPLER PÅ BYGGEVARER','small')
    def vector(d,color='#9c9279',width=.65):
        return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
    def clipped(ident,shape,marks):
        return f'<defs><clipPath id="{ident}">{shape}</clipPath></defs><g clip-path="url(#{ident})">{marks}</g>'
    # 1. Trunk: bark outside, annual rings on the cut end.
    s+=path('M85 101L191 71A22 32 0 0 1 191 135L85 165Z','edge','#c7aa7f')
    for off in [0,8,17]:
        s+=vector(f'M108 {125+off}L136 {117+off}l7-1L179 {104+off}l11-2','#8d7c5f',.7)
    s+='<ellipse cx="85" cy="133" rx="22" ry="32" class="edge" style="fill:#e5d9bb"/>'
    for rx,ry in [(15,24),(8,15),(3,6)]:s+=f'<ellipse cx="85" cy="133" rx="{rx}" ry="{ry}" fill="none" stroke="#9d8b65" stroke-width=".7"/>'
    s+=text(121,193,'Træ · stammestykke','small','middle')
    # Thin, fine-textured panel; no generic insulation hatch.
    s+=group(box(0,0,0,190,30,24,'#d7c19a'),350,156)
    marks=''
    for row in range(5):
        for col in range(13):
            x=352+col*14+(row%2)*4;y=133+row*4.5
            marks+=vector(f'M{x} {y}l{4+(col%3)} {-1 if col%2 else 1}','#a49475',.45)
    s+=clipped('sample-wood-panel','<rect x="350" y="132" width="190" height="24"/>',marks)
    s+=text(350,193,'Træfiberplade','small')+line(241,133,323,133,'flow')
    # 2. Hollow, jointed cereal stalks: varied cut heights, visible lumens.
    for x,tilt,top in [(58,14,226),(83,7,215),(109,-4,225),(139,9,214),(169,-8,231)]:
        s+=path(f'M{x} 291Q{x+tilt*.6} 253 {x+tilt} {top}L{x+tilt+5} {top+1}Q{x+5+tilt*.6} 254 {x+5} 292Z','edge','#e1c98f')
        for frac in [.36,.74]:
            yy=291+(top-291)*frac;xx=x+tilt*frac;s+=vector(f'M{xx-1} {yy}l7 1','#8e825f',.9)
        s+=f'<ellipse cx="{x+tilt+2.5}" cy="{top+.5}" rx="2.8" ry="1.5" fill="#8b7c56" stroke="{INK}" stroke-width=".7"/>'
        s+=f'<ellipse cx="{x+tilt+2.5}" cy="{top+.5}" rx="1.6" ry=".65" fill="#f8f2dc"/>'
    s+=text(121,325,'Halm · kornstrå','small','middle')
    # Slightly ragged bale, stalk direction transverse to its two strings.
    front='M350 242L374 240L402 242L429 241L458 242L486 240L514 242L540 241L541 294L514 296L486 294L457 296L428 294L400 295L374 294L350 296Z'
    s+=path('M350 242L367 231L557 231L540 242Z','edge','#efe0b5')
    s+=path('M540 242L557 231L558 284L540 296Z','edge','#c9b98f')
    s+=path(front,'edge','#e0c68d');marks=''
    for row in range(9):
        yy=246+row*5.5
        for col in range(5):
            xx=349+col*42+(row%2)*8
            marks+=vector(f'M{xx} {yy}l30 {-1 if row%2 else 1}','#a18d5d',.6)
    s+=clipped('sample-bale-front',f'<path d="{front}"/>',marks)
    for x in [394,490]:s+=vector(f'M{x} 295V242l17-11','#656f60',1.15)
    for x,y in [(350,256),(350,283),(540,250),(541,282)]:s+=vector(f'M{x-3} {y+2}l7-1','#a18d5d',.65)
    s+=text(350,325,'Halm i balle','small')+line(241,269,323,269,'flow')
    # 3. Hemp stem -> visibly different outer fibres and woody pieces.
    s+=path('M64 488L69 354L80 355L75 490Z','edge','#c4c6a4')
    s+=path('M69 354Q74 351 80 355L79 364L69 363Z','edge','#e7d9ad')
    for yy in [382,433,471]:s+=vector(f'M67 {yy}l11 1','#7f8c70',.7)
    # A narrow outer rind peels away; it is not a broad strap.
    s+=path('M79 381Q90 387 94 400L91 403Q87 391 78 389Z','edge','#c9b78f')
    s+=vector('M94 402H123V384H146M123 402V479H146','#a0a89a',.8)
    for i in range(9):
        yy=367+i*4.7
        s+=vector(f'M150 {yy}C171 {yy-4} 190 {yy+5} 220 {yy-2}','#a99b7b',.8)
    s+=text(186,426,'Lange fibre','small','middle')
    for x,y,angle in [(153,464,-12),(176,460,19),(197,467,-18),(160,480,14),(184,482,-8),(208,483,25),(174,495,6)]:
        s+=f'<g transform="rotate({angle} {x} {y})">'+poly([(x,y),(x+15,y-1),(x+17,y+4),(x+2,y+6)],'#c7ad7b','edge')+'</g>'
    s+=text(186,525,'Skæver','small','middle')+text(186,546,'Korte veddele','micro','middle')
    s+=text(72,536,'Hampestængel','small','middle')
    # A soft fibre mat with fibrous, uneven edge. The second arrow ends
    # at a separate hard block; neither route crosses the other object.
    mat='M350 374Q363 371 374 374T398 374T422 374T446 374T470 374T494 374T518 374L540 374L541 396Q529 399 517 396T493 396T469 396T445 396T421 396T397 396T373 396L350 397Z'
    s+=path('M350 374L366 364L556 364L540 374Z','edge','#f2ead7')
    s+=path('M540 374L556 364L557 386L541 396Z','edge','#d3cebb')
    s+=path(mat,'edge','#e6ddc4');marks=''
    for i in range(31):
        xx=351+i*6.2;yy=379+(i%3)*4
        marks+=vector(f'M{xx} {yy}q-2 5 2 9m-1-7l4 5','#b3a98d',.55)
    s+=clipped('sample-hemp-mat',f'<path d="{mat}"/>',marks)
    s+=text(350,420,'Hampefibermåtte','small')
    s+=group(box(0,0,0,190,30,43,'#dfd8c6'),350,499)
    marks=''
    for row in range(4):
        for col in range(10):
            xx=354+col*18+(row%2)*5+((col*7+row*3)%9-4);yy=461+row*9+((col*3+row*7)%5-2)
            length=7+(col*5+row*3)%7;angle=((col*31+row*47)%105)-52
            marks+=f'<g transform="rotate({angle} {xx} {yy})">'+poly([(xx,yy),(xx+length-2,yy-1),(xx+length,yy+2),(xx+2,yy+3)],['#b7a27b','#c2b18c','#aa9672'][(col+row)%3],'')+'</g>'
    s+=clipped('sample-hemp-block','<rect x="350" y="456" width="190" height="43"/>',marks)
    s+=text(350,525,'Hamp-kalkblok','small')+text(350,546,'Skæver + kalkmørtel','micro')
    s+=line(241,383,323,383,'flow')+line(241,480,323,480,'flow')
    # 4. Dried ribbon-like leaves, with parallel edges and blunt ends.
    # Several folds make the material look gathered, not like pointed reeds.
    for i,(x,y,dx,dy) in enumerate([(54,632,116,-49),(67,644,126,-38),(76,626,117,-27),(89,645,105,-55),(57,611,136,12)]):
        ww=5+(i%2)
        d=f'M{x} {y}C{x+38} {y-18} {x+dx-35} {y+dy+14} {x+dx} {y+dy}q{ww/2} 1 {ww} 3C{x+dx-31} {y+dy+18} {x+42} {y-12} {x+ww} {y+4}Z'
        s+=path(d,'edge',['#c6bea4','#dbd1b2','#bcb69c'][i%3])
        s+=vector(f'M{x+2} {y+1}C{x+41} {y-14} {x+dx-31} {y+dy+14} {x+dx+2} {y+dy+2}','#a49d83',.55)
    s+=text(121,680,'Ålegræs · tørre blade','small','middle')
    # Visible fill inside an open wool net, following the Læsø case.
    bundle='M370 590C353 590 347 603 349 622C350 640 360 648 378 647L526 648C544 649 553 637 551 619C550 601 542 591 526 590Z'
    s+=path(bundle,'edge','#d7cfb3');marks=''
    for i in range(22):
        xx=350+i*9;yy=594+(i%4)*9
        marks+=vector(f'M{xx} {yy}q-6 16 4 41m-1-34q4 14-1 24','#aaa086',.75)
    for xx in range(290,610,18):
        marks+=vector(f'M{xx} 580L{xx+80} 660','#748371',.75)
        marks+=vector(f'M{xx} 580L{xx-80} 660','#748371',.75)
    s+=clipped('sample-wool-net',f'<path d="{bundle}"/>',marks)
    s+=text(350,680,'Ålegræs i uldnet','small')+text(350,702,'Læsø · Det Moderne Tanghus','micro')
    s+=line(241,620,323,620,'flow')
    return s

def sea_roles():
    s=text(30,36,'SAMME RÅVARE · TRE PLACERINGER','small')
    s+=number(35,85,'A')+text(61,91,'Løst fyld i konstruktionen')
    s+=rect(150,119,260,116,WOOD,'edge')+rect(170,131,220,92,'url(#ribbons)')
    s+=line(170,119,170,235)+line(390,119,390,235)
    s+=rect(150,175,75,60,'#eeeae0','edge')
    s+=text(445,175,'Åbnet','small')+text(445,199,'vægfag','small')
    s+=number(35,292,'B')+text(61,298,'En polstret loftflade')
    s+=text(150,324,'PANEL · LODRET SNIT','micro')
    # Installed orientation: room below. Infill is retained within a frame,
    # not suspended below a continuous wooden plate.
    s+='<g transform="translate(400 340) rotate(90)">'+insulation_rect(0,0,60,230)+'</g>'
    for x in [150,400]:s+=rect(x,340,20,60,'url(#endgrain)','cut')
    # A cross-list cut perpendicular to its length; its room face is flush.
    s+=rect(265,386,20,14,'url(#endgrain)','cut')
    # Two contiguous textile bands, folded around the edge. Thickness enlarged
    # for reading, with no air gap or invented glue layer.
    s+=path('M147 369V403H423V369H420V400H150V369Z','edge','#bdcbbf')
    s+=path('M144 369V406H426V369H423V403H147V369Z','edge','#f6f2e6')
    # One indicative staple into the side of the timber frame, not an exact fixing design.
    s+=path('M143 381V385M143 383H155','edge')
    s+=call(158,362,30,359,'Træramme')
    s+=call(144,383,30,412,'Hæftning')
    s+=call(226,359,565,347,'Ålegræs','end')
    s+=call(275,393,565,378,'Tværliste','end')
    s+=call(354,401.5,565,426,'Stout · inderstof','end',radius=.8)
    s+=call(314,404.5,565,454,'Hørstof · synligt','end',radius=.8)
    s+=text(30,484,'Rummet er under panelet. Stoflag er grafisk forstørret.','micro')
    s+=number(35,505,'C')+text(61,511,'Bundter mod vejret')
    s+=rect(145,538,260,128,WOOD)
    for i,x in enumerate([150,233,316]):
        s+=rect(x,540,75,127,'url(#ribbons)','edge',28)
        ident='net-'+str(i)
        s+=f'<defs><clipPath id="{ident}"><rect x="{x}" y="540" width="75" height="127" rx="28"/></clipPath></defs><g clip-path="url(#{ident})">'
        for yy in range(490,700,21):
            s+=line(x,yy,x+75,yy+75,'rear')+line(x,yy+75,x+75,yy,'rear')
        s+='</g>'
    s+=call(378,604,555,596,'Net af uld','end')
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
    s=text(30,35,'LODRET SNIT · AFSLUTNING VED FACADENS FOD','micro')
    s+=text(94,81,'INDE','micro')+text(450,81,'UDE','micro')
    s+=insulation_rect(137,115,163,350)+rect(115,115,22,350,'url(#timber)','cut')
    s+=rect(115,465,185,25,WOOD,'cut')+rect(115,490,185,3,'#293c34','')
    s+=rect(115,493,200,160,'url(#mineral)','')+path('M115 652V493H315V652','cut')
    s+=rect(300,115,10,320,'#c8d0c2','cut')+rect(375,115,24,300,'url(#timber)','cut')
    # A horizontal batten outside the section plane; no invented solid barrier in the cavity.
    s+=rect(343,115,17,279,WOOD,'rear dash')
    # Flashing laps below the wind barrier and ends in a distinct free drip.
    s+=path('M299 420V445L429 465V484L433 488','cut')
    s+=path('M312 415V440L435 460V499','flow')
    s+=path('M408 160V394Q408 422 452 451V516','flow')
    s+=path('M449 539q-10 15 0 20q11-5 0-20','edge','#bed1d4')
    s+=path('M448 433H326V263','flow dash')
    s+=number(465,119,5)+line(452,119,309,132,'guide')
    s+=number(465,160,6)+line(452,160,327,180,'guide')
    s+=number(465,201,7)+line(452,201,387,221,'guide')
    s+=call(326,312,562,291,'Luft ind i','end')+text(562,315,'hulrummet','small','end')
    s+=call(430,480,562,478,'Fri drypkant','end')
    s+=call(205,491,560,591,'Adskillelse mod fugt','end')
    s+=path('M315 615H418L560 647','rear')+text(518,676,'Terræn','small')
    s+=text(30,704,'5 Vindspærre   6 Facadehulrum   7 Regnskærm','small')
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
    # A continuous vertical section, with both bounding skins in contact with the fill.
    s+=rect(365,349,18,153,'#eeeae0','cut')+insulation_rect(383,349,82,153)+rect(465,349,9,153,'#c8d0c2','cut')
    s+=text(365,330,'Inde','micro')+text(474,330,'Ude','micro','end')
    s+=text(329,537,'Lodret snit','small')+text(329,563,'Afgrænset af andre lag','micro')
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
            if i==1:
                # Four supports carry a separate, sloping cover above the package.
                posts=''
                for xx in [-26,260]:
                    a,b=p(xx,102,-18),p(xx,102,95);posts+=line(*a,*b,'rear')
                s+=group(posts,115,y+153)
            s+=group(body,115,y+153 if i==1 else y+117)
            if i==1:
                cover=poly([p(-26,-6,90),p(260,-6,90),p(260,102,95),p(-26,102,95)],'#d9e4e1')
                cover+=poly([p(-26,-6,90),p(260,-6,90),p(260,-6,87),p(-26,-6,87)],'#bfcfcb')
                for xx in [-26,260]:
                    a,b=p(xx,-6,-18),p(xx,-6,87);cover+=line(*a,*b,'guide')
                s+=group(cover,115,y+153)
                s+=text(440,y+73,'Fri luft','small')+text(440,y+97,'over varen','micro')
        else:
            # A front view of one open field; no loose panel masquerades as a wall layer.
            s+=rect(155,y+37,240,122,WOOD)+rect(171,y+51,208,94,'url(#fibre)')
            s+=line(171,y+37,171,y+159)+line(379,y+37,379,y+159)
            s+=text(274,y+137,'A','small','middle')+circle(274,y+86,14,'none','seal')
            s+=circle(274,y+86,2,INK,'')+line(289,y+86,420,y+86,'guide')
            s+=text(429,y+81,'Resultat · sted','micro')+text(429,y+105,'Metode · dato','micro')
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
    # One layered wall in vertical section, rather than three offset wall panels.
    s+=rect(285,540,12,140,'#e3e6df','cut')+insulation_rect(297,540,58,140)+rect(355,540,12,140,'#e3e6df','cut')
    s+=poly([(367,610),(346,610),(346,636),(367,636)],'#faf9f3','')+path('M367 610H346V636H367','edge')
    s+=line(140,680,540,680,'edge')+flame(199,658,.73)+line(220,624,271,624,'move')
    s+=person(475,680,1.0)+call(355,622,408,540,'El-dåse')
    s+=text(30,577,'Brandpåvirkning','micro')+text(412,700,'Rumside','micro')
    s+=text(285,520,'ÉN VÆG I SNIT','micro','middle')
    s+=text(30,702,'Princip · ingen tildelt brandmodstand','micro')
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

def forest_plan(x,y,w,h):
    """A cropped canopy plan: conventional landscape entourage, no site survey."""
    ident=f'forest-{x}-{y}'
    s=f'<defs><clipPath id="{ident}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
    s+=rect(x,y,w,h,'#eff1e9','')+f'<g clip-path="url(#{ident})">'
    for row in range(5):
        for col in range(6):
            cx=x+col*w/4.5+sin(row*3+col)*9;cy=y+row*h/3.6+cos(col*2+row)*7
            radius=w*(.118+.019*sin(col*7+row*3));pts=[]
            for k in range(14):
                angle=2*pi*k/14;rr=radius*(1+.08*sin(angle*3+col)+.05*cos(angle*5+row));pts.append((cx+rr*cos(angle),cy+.86*rr*sin(angle)))
            mid=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
            start=mid(pts[-1],pts[0]);d=f'M{start[0]:.2f} {start[1]:.2f}'
            for k,a in enumerate(pts):
                m=mid(a,pts[(k+1)%len(pts)]);d+=f'Q{a[0]:.2f} {a[1]:.2f} {m[0]:.2f} {m[1]:.2f}'
            s+=path(d+'Z','rear','#d9dfd1' if (col+row)%3 else '#e6eadf')+circle(cx,cy,.65,'#75846f','')
    return s+'</g>'+rect(x,y,w,h,'none','rear')

def carbon():
    s=text(30,35,'FYSISK LAGER · MULIGE SENERE FORLØB','small')+forest_plan(30,126,145,120)
    s+=text(30,78,'CO₂ i atmosfæren','micro')+path('M72 92V113','flow')
    s+=text(104,277,'Vækst og optag','small','middle')
    # The same frontal component appears at the same scale before possible reuse.
    component=rect(0,0,94,120,WOOD)+rect(12,12,70,96,'url(#fibre)')
    s+=group(component,254,126)+line(173,184,238,184,'flow')
    s+=text(301,277,'I bygningen','small','middle')
    s+=path('M360 184H406V146H454','flow')+path('M406 184V284H454','flow')
    s+=group(component,466,86)+text(513,71,'Muligt genbrug','small','middle')
    s+=text(476,290,'CO₂','big')+text(403,323,'Frigivelse, fx forbrænding','micro')
    s+=text(30,367,'REGNSKABETS MODULER','small')
    for x,w,letter,words in [(30,159,'A',['Fremstilling','og byggeri']),(189,159,'B',['Brug','og udskiftning']),(348,147,'C',['Efter','endt brug'])]:
        s+=line(x,400,x+w,400)+line(x,512,x+w,512,'rear')+text(x+10,441,letter,'big')
        for i,word in enumerate(words):s+=text(x+10,476+23*i,word,'small')
    s+=line(514,390,514,527,'guide dash')+text(551,441,'D','big','middle')+text(550,477,'Udenfor','micro','middle')+text(550,500,'systemet','micro','middle')
    s+=text(30,588,'Et negativt A1–A3 er begyndelsen af en læsning.')+text(30,635,'Fysisk lager og regnskab er forskellige beskrivelser.','small')
    s+=text(30,699,'Ingen mængder eller klimatal er beregnet her.','small')
    return s

def landscape():
    s=text(30,35,'HVOR KOMMER RÅVAREN FRA?','small')
    # Two independent plan excerpts replace an invented landscape perspective.
    s+=rect(30,90,235,210,'#f2efe2','rear')
    for i in range(13):
        yy=105+14*i;s+=path(f'M40 {yy}Q142 {yy-9} 255 {yy+2}','hatch')
    s+=path('M42 96L109 294M176 94L236 297','rear')
    s+=forest_plan(335,90,235,210)
    s+=text(30,329,'Mark · planudsnit','small')+text(335,329,'Skov · kroneplan','small')
    s+=line(187,346,223,424,'flow')+line(445,346,401,424,'flow')
    s+=rect(180,440,100,57,'url(#fibre)')+rect(350,440,100,57,'url(#timber)')
    s+=path('M88 347L66 450V510','flow dash')+text(30,546,'Andre anvendelser','small')
    s+=line(230,507,230,535,'flow')+line(400,507,400,535,'flow')
    s+=text(315,572,'Undersøg for hver vare','small','middle')+text(315,600,'Bearbejdning · bestanddele · kilde','small','middle')
    for x,name in [(230,'Vare A'),(400,'Vare B')]:
        s+=line(x,613,x,636,'flow')+rect(x-62,646,124,34,'#eef0e7')+text(x,669,name,'small','middle')
    s+=text(310,708,'Principielle udsnit; ingen bestemt mark eller skov er kortlagt.','micro','middle')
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
    s+=text(85,102,'FORSIDE','micro')+text(454,102,'SNIT B–B','micro')
    # Orthographic front and a cut through the right-hand full-height stud.
    s+=rect(98.5,173.5,273,273,'url(#fibre)','cut')
    for x in [85,371.5]:s+=rect(x,160,13.5,300,'url(#timber)','cut')
    for y in [160,446.5]:s+=rect(98.5,y,273,13.5,WOOD,'cut')
    s+=rect(450,160,54,300,'url(#timber)','cut')
    s+=path('M378.25 132V153M378.25 467V482','section')+text(378.25,124,'B','micro','middle')+text(378.25,503,'B','micro','middle')
    s+=call(378,226,540,73,'45 × 180 mm','end')
    # Outer dimensions originate at the outer edges; clear dimensions at the inner edges.
    for x in [85,385]:s+=line(x,465,x,533,'guide')
    s+=dim(85,520,385,520,'1.000 mm',235,550)
    s+=line(47,160,80,160,'guide')+line(47,460,80,460,'guide')
    s+=dim(55,160,55,460,'',0,0)
    s+='<text x="40" y="310" class="small" text-anchor="middle" transform="rotate(-90 40 310)">1.000 mm</text>'
    s+=dim(98.5,408,371.5,408,'910 mm',235,398)
    s+=rect(240,272,79,29,'#faf9f3','')+dim(235,173.5,235,446.5,'910 mm',242,292,'start')
    for x in [450,504]:s+=line(x,467,x,533,'guide')
    s+=dim(450,520,504,520,'180 mm',477,550)
    s+=text(30,594,'m','big')+text(100,591,'Træ: 2 × 1,00 + 2 × 0,91 = 3,82 m','small')
    s+=text(30,644,'m²','big')+text(100,640,'Et helt fladelag: 1,00 m² før overlap','small')
    s+=text(30,694,'m³','big')+text(100,690,'Isolering: 0,91 × 0,91 × 0,18 ≈ 0,149 m³','small')
    return s

def cover_wall():
    """Exterior cutaway with plain rectangular rough boards, without rebates.

    Generic drawing choices: 19 x 150 mm, 125 mm vertical course pitch.
    Parallel boards incline so that the back of each upper board rests on
    the lower board's front. These are illustrative choices, not source
    minima, a product match or a release for construction.
    Four groups are graphically separated to reveal seven functions.
    """
    # Cover-only oblique parallel view. The depth vector is in the
    # projection kernel, so all overlap tests still use true geometry.
    def project(x,d,z):return .75*x+.55*d,.15*x-.38*d-z
    faces=[]
    def face(coords,fill,weight,edge_weights=None):
        pts=[project(*v) for v in coords]
        qs=[(.55/.75)*x-d+(.38+.15*.55/.75)*z for x,d,z in coords]
        (u0,v0),(u1,v1),(u2,v2)=pts[:3]
        det=(u1-u0)*(v2-v0)-(u2-u0)*(v1-v0)
        assert abs(det)>1e-8
        a=((qs[1]-qs[0])*(v2-v0)-(qs[2]-qs[0])*(v1-v0))/det
        b=((u1-u0)*(qs[2]-qs[0])-(u2-u0)*(qs[1]-qs[0]))/det
        depth=lambda u,v,A=a,B=b,C=qs[0]-a*u0-b*v0:A*u+B*v+C
        edges=list(zip(coords,coords[1:]+coords[:1]))
        faces.append(dict(points=pts,depth=depth,fill=fill,weight=weight,
                          edges=[(project(*a),project(*b),w) for (a,b),w in zip(edges,edge_weights or [weight]*len(edges))]))
    def block(x,d,z,w,dd,h,fill,weight):
        face([(x,d,z),(x+w,d,z),(x+w,d,z+h),(x,d,z+h)],fill,weight)
        # Material lines are subordinate, direct vectors. No raster tiles.
        if fill==FIBRE:
            def xy(xx,zz):
                u,v=project(xx,d,zz);return f'{u:.3f} {v:.3f}'
            curves=[]
            columns=2 if w>100 else 1
            cell=(w-16)/columns
            for col in range(columns):
                xx=x+8+col*cell
                for direction in [0,1]:
                    zz=z+h-5
                    left,right=(xx+3,xx+cell-3) if not direction else (xx+cell-3,xx+3)
                    curve='M'+xy(left,zz)
                    while zz>z+5:
                        end=max(z+5,zz-34);step=zz-end
                        curve+='C'+xy(left,zz-step*.58)+' '+xy(right,zz-step*.42)+' '+xy(right,end)
                        left,right=right,left;zz=end
                    curves.append(curve)
            faces[-1]['detail']=(''.join(curves),'#a7a995',.45)
        if fill==WOOD and h>3*w:
            curves=[]
            for frac in [.28,.72]:
                xx=x+w*frac
                pts=[project(xx,d,z+4),project(xx-1,d,z+h*.35),project(xx+1,d,z+h*.6),project(xx,d,z+h-4)]
                curves.append('M'+f'{pts[0][0]:.3f} {pts[0][1]:.3f}'+'C'+' '.join(f'{u:.3f} {v:.3f}' for u,v in pts[1:]))
            faces[-1]['detail']=(''.join(curves),'#bbb08f',.3)
        side='#cdbf9e' if fill==WOOD else '#dedfcf' if fill==FIBRE else fill
        top='#f0e7d2' if fill==WOOD else fill
        face([(x+w,d,z),(x+w,d+dd,z),(x+w,d+dd,z+h),(x+w,d,z+h)],side,weight*.65)
        face([(x,d,z+h),(x+w,d,z+h),(x+w,d+dd,z+h),(x,d+dd,z+h)],top,weight*.7)
        if fill==FIBRE:
            # A few fibres on the exposed horizontal cut identify the same
            # infill and keep the shoulder from reading as a solid shelf.
            marks=[]
            for frac in [.18,.39,.61,.82]:
                xx=x+w*frac
                pts=[project(xx,d+5,z+h),project(xx+2,d+dd*.35,z+h),project(xx-2,d+dd*.65,z+h),project(xx+1,d+dd-5,z+h)]
                marks.append('M'+f'{pts[0][0]:.3f} {pts[0][1]:.3f}'+'C'+' '.join(f'{u:.3f} {v:.3f}' for u,v in pts[1:]))
            faces[-1]['detail']=(''.join(marks),'#a7a995',.45)

    k=.4;thickness=19;breadth=150;pitch=125
    sn=thickness/pitch;cs=(1-sn*sn)**.5
    A=(0,0);B=(breadth*sn,breadth*cs)
    C=(B[0]+thickness*cs,B[1]-thickness*sn)
    D=(thickness*cs,-thickness*sn)
    H=(3*pitch+B[1])*k;W=210
    # The d offsets below are display translations, NOT physical cavities.
    # The two real cavities stay bounded by battens and backing planes.
    facade=340;structure=680;inside=1060
    # Group B: complete wind plane and vertical cavity battens.
    block(0,facade+10,0,W,3,H,'#c8d0c2',.9)
    for x in [0,W-18]:block(x,facade,0,18,10,H,WOOD,1.15)
    # Group C: one complete framed and filled bay; no cutaway hides it.
    for x in [0,W-18]:block(x,structure,0,18,72,H,WOOD,1.25)
    for zz in [0,H-18]:block(18,structure,zz,W-36,72,18,WOOD,1.25)
    block(18,structure,18,W-36,72,H-36,FIBRE,.9)
    # Group D: enough membrane is removed graphically to expose the true
    # service cavity and the wide room-side lining behind its batten.
    # Illustrative 45 mm service zone (.4 drawing units/mm), not a
    # dimension adopted in the pavilion. Its backing gets a quiet tone
    # in the open bay; no extra panel or physical joint is introduced.
    service_depth=18
    block(0,inside+.8+service_depth,0,W,4,H,'#eeeae0',.7)
    face([(82,inside+.8+service_depth,0),(132,inside+.8+service_depth,0),(132,inside+.8+service_depth,H),(82,inside+.8+service_depth,H)],'#dce0d3',0)
    for x in [0,132]:block(x,inside+.8,0,18,service_depth,H,WOOD,1.0)
    block(0,inside,0,82,.8,H,'#b89586',1.0)
    # Group A: four ordinary rectangular boards, still lapped together.
    batten=C[0]*k
    # A separate starter packer supports the first board's inclination.
    # It is in front of the battens, not across the ventilation cavity.
    z1,z2=0,10
    rear=lambda z:(thickness/cs+z/k*sn/cs)*k
    pack=[(rear(z1),z1),(rear(z2),z2),(batten,z2),(batten,z1)]
    face([(W,d,z) for d,z in pack],'#cdbf9e',1.3)
    face([(0,*pack[1]),(W,*pack[1]),(W,*pack[2]),(0,*pack[2])],'#f0e7d2',.8)
    for course in range(4):
        z0=course*pitch*k;right=W
        def v(x,d,z):return (x,d*k,z0+z*k)
        # Each end is a rectangle in its own inclined plane: no tongue,
        # groove, rebate or taper. The lap is created by assembly alone.
        face([v(0,*A),v(right,*A),v(right,*B),v(0,*B)],WOOD,1.1,[1.1,1.55,.65,1.0])
        marks=[]
        for frac,start,end in [(.27,.08,.84),(.58,.2,.94),(.78,.04,.65)]:
            zz=B[1]*frac;dd=B[0]*frac
            pts=[project(*v(right*start,dd,zz)),project(*v(right*(start+.2),dd,zz+.6)),project(*v(right*(end-.2),dd,zz-.6)),project(*v(right*end,dd,zz))]
            marks.append('M'+f'{pts[0][0]:.3f} {pts[0][1]:.3f}'+'C'+' '.join(f'{u:.3f} {v:.3f}' for u,v in pts[1:]))
        faces[-1]['detail']=(''.join(marks),'#b6aa88',.3)
        face([v(0,*B),v(right,*B),v(right,*C),v(0,*C)],'#efe5ce',.7)
        face([v(right,*a) for a in [A,B,C,D]],'#cdbf9e',1.65,[1.65,.75,.65,1.0])
    # Fills first, contours second: later face paint cannot erase half the
    # weight of a foreground edge. Both passes use the same visibility.
    xs=[x for f in faces for x,y in f['points']]
    ys=[y for f in faces for x,y in f['points']]
    left,right,bottom,top=min(xs)-10,max(xs)+10,min(ys)-10,max(ys)+10
    clip_frame=f'M{left} {bottom}H{right}V{top}H{left}Z'
    defs='';visible=[]
    for i,f in enumerate(faces):
        clips=[]
        for j,g in enumerate(faces):
            if i==j:continue
            overlap=polygon_intersection(f['points'],g['points'])
            if not overlap:continue
            diffs=[g['depth'](*v)-f['depth'](*v) for v in overlap]
            assert not(min(diffs)<-1e-5 and max(diffs)>1e-5),(i,j,diffs)
            if sum(diffs)/len(diffs)>1e-5:
                ident=f'cover-{i}-{j}'
                hole='M'+'L'.join(f'{x:.8f} {y:.8f}' for x,y in g['points'])+'Z'
                defs+=f'<clipPath id="{ident}" clipPathUnits="userSpaceOnUse"><path d="{clip_frame}{hole}" clip-rule="evenodd"/></clipPath>'
                clips.append(ident)
        visible.append(''.join(f'<g clip-path="url(#{c})">' for c in clips))
        f['close']='</g>'*len(clips)
    s='<defs>'+defs+'</defs>'
    # Fine solid registration lines connect corresponding corners of ONE
    # assembly. They are drawn behind every material face, not as ghosts.
    for xx,zz in [(0,0),(W,H)]:
        u0,v0=project(xx,0,zz);u1,v1=project(xx,inside+22.8,zz)
        s+=f'<path d="M{u0} {v0}L{u1} {v1}" fill="none" stroke="#7e9185" stroke-width=".7"/>'
    for f,opens in zip(faces,visible):s+=opens+poly(f['points'],f['fill'],'')+f['close']
    for f,opens in zip(faces,visible):
        if 'detail' in f:
            d,color,width=f['detail']
            s+=opens+f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"/>'+f['close']
    # One hierarchy for long seams, true end cuts and quiet return edges.
    for i in sorted(range(len(faces)),key=lambda i:max(e[2] for e in faces[i]['edges'])):
        f=faces[i];s+=visible[i]
        for weight in sorted(set(e[2] for e in f['edges'])):
            d=''.join(f'M{a[0]:.3f} {a[1]:.3f}L{b[0]:.3f} {b[1]:.3f}' for a,b,w in f['edges'] if w==weight)
            s+=f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{weight}" stroke-linejoin="round" stroke-linecap="round"/>'
        s+=f['close']
    s+='<g fill="#f5f1e5" font-family="Arial,sans-serif" font-size="25">'
    s+='<text x="0" y="68" style="fill:#f5f1e5;font-size:25px">UDE</text>'
    s+='<text x="585" y="-652" style="fill:#f5f1e5;font-size:25px">INDE</text>'
    s+='</g>'
    return s

DRAWINGS=[('01-proever.svg','Genkendelige råvarestudier og eksempler på former',samples),('02-laesoe.svg','Tre placeringer af ålegræs',sea_roles),('03-vaeggen.svg','Samlet væg og registreret lagforløb',wall),('04-tykkelsen.svg','Samme varmeretning i to isoleringssnit',thickness),('05-luften.svg','To transportveje og tætning om et kabel',air),('06-regnen.svg','Vandets vej ud ved facadefoden',rain),('07-forsoeget.svg','Forsøgsprøve og indbygget materiale',laboratory),('08-lukningen.svg','Samme leverance gennem byggeforløbet',closing),('09-branden.svg','Prøve, beklædning og samlet bygningsdel',fire),('10-lyden.svg','Lydens vej i to arkitektoniske planer',sound),('11-kulstoffet.svg','Kulstoflager og separate beregningsmoduler',carbon),('12-landskabet.svg','Landskab, råvarestrømme og en konkret vare',landscape),('13-skruen.svg','Frigørelse og genmontage vinkelret på facaden',screw),('14-maengden.svg','Målsat forside og snit af samme regneprøve',quantity)]

def save(name,title,body,viewbox='0 0 600 720'):
    (OUT/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title>{DEFS}{body}</svg>')

if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    save('00-omslag.svg','Hele vægopbygningen vist i fire grafisk adskilte grupper','<rect x="-30" y="-690" width="810" height="810" fill="#273c34"/>'+cover_wall(),'-30 -690 810 810')
    for filename,title,drawing in DRAWINGS:save(filename,title,drawing())
    geometry={'unit':'m','status':'Geometrisk regneprøve, ikke statisk dimensioneret','width':1,'height':1,'timber_cross_section':[.045,.18],'members':[{'count':2,'length':1},{'count':2,'length':.91}],'timber_length':3.82,'timber_volume':.030942,'insulation_volume':.149058,'face_area_before_overlaps':1,'excluded':['Fastgørelser','Øvrige lag','Overlap','Indkøb og spild'],'thermal_reading_example':{'product':'Gutex Thermoflex','edition':'2026-08','lambda_D_W_mK':.036,'thickness_m':.180,'R_D_m2K_W':5,'scope':'Kun homogent lag, ikke væggens U-værdi'}}
    (OUT.parent/'geometri.json').write_text(json.dumps(geometry,ensure_ascii=False,indent=2)+'\n')
