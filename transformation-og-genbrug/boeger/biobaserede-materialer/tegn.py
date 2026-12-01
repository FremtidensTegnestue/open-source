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

def insulation_rect(x,y,w,h,cls='cut',ident=None):
    """Conventional looped insulation symbol in a cut, not a botanical texture."""
    ident=ident or 'ins-'+str(x)+'-'+str(y)+'-'+str(w)+'-'+str(h)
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

def wall_projection(x, depth, z):
    """Oblique view of the assembled teaching model, from the room side."""
    return .97*x + .84*depth, .15*x - .30*depth - .74*z


def wall_part():
    # Every front/top/right face is clipped by surfaces that are geometrically nearer.
    # No painting-order shortcut; components and section coordinates remain unchanged.
    faces=[]
    ux,vx = wall_projection(1,0,0)
    ud,vd = wall_projection(0,1,0)
    _,vz = wall_projection(0,0,1)
    for c in wall_components():
        x,d,z,w,dd,h=[c[k] for k in ['x','depth','z','w','d','h']]
        timber=c['layer'] in [2,6,7] or c['id'].startswith('stud') or c['id'] in ['top','bottom']
        horizontal=c['id'] in ['top','bottom'] or c['id'].startswith('batten-')
        for face,coords in [('front',[(x,d,z),(x+w,d,z),(x+w,d,z+h),(x,d,z+h)]),('right',[(x+w,d,z),(x+w,d+dd,z),(x+w,d+dd,z+h),(x+w,d,z+h)]),('top',[(x,d,z+h),(x+w,d,z+h),(x+w,d+dd,z+h),(x,d+dd,z+h)])]:
            # All three depth functions return the model x-coordinate on the
            # view ray. Larger x is closer to the observer.
            if face=='front':depth=lambda u,v,D=d:(u-ud*D)/ux
            elif face=='right':depth=lambda u,v,X=x+w:X
            else:depth=lambda u,v,Z=z+h:(v-vd*u/ud-vz*Z)/(vx-vd*ux/ud)
            fill=c['fill']
            if timber:fill='url(#endgrain)' if (horizontal and face=='right') or (not horizontal and face=='top') else WOOD if horizontal else 'url(#timber)'
            if face=='right' and timber and not horizontal:fill='#cfbf9d'
            if face=='top' and c['layer']==5:fill='#b1beae'
            faces.append(dict(points=[wall_projection(*v) for v in coords],depth=depth,fill=fill,id=c['id']+'-'+face))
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
        face_id = f['id']
        s+=opens+f'<g data-wall-face="{face_id}">'+poly(f['points'],f['fill'])+'</g>'+'</g>'*len(clips)
    return s

def wall():
    ox, oy = 85, 314
    section_z = 120
    labels = ('Indvendig beklædning', 'Installationsrum', 'Tæthedsplan',
              'Træskelet og isolering', 'Vindspærre', 'Facadehulrum', 'Regnskærm')
    s = ['''<style>
      .w-title{font:30px Georgia,serif}.w-head{font:24px Georgia,serif}
      .w-side{font:bold 15px Arial,sans-serif;letter-spacing:1px;fill:#526257}
      .w-label{font:18px Arial,sans-serif}.w-lead{stroke:#65756a;stroke-width:.95;fill:none}
      .w-span{stroke:#263d35;stroke-width:1.5;fill:none}
      .w-plane{stroke:#934f37;stroke-width:1.65;stroke-dasharray:11 4 2 4;fill:none}
      .w-a{font:bold 18px Arial,sans-serif;fill:#854731}
      .w-id{font:bold 15px Arial,sans-serif;fill:#fffdf1}
      </style><desc>Læs numrene fra 1 til 7 i rumtegningen og i det vandrette snit.
      Installationsrummet og facadehulrummet er frie mellemrum. Det tynde tæthedsplan
      ligger på den indvendige side af skelettet, vindspærren på den udvendige.</desc>''']
    def badge(x, y, n):
        return (circle(x, y, 10.8, '#30473e', '')
                + text(x, y+5, str(n), 'w-id', 'middle'))

    def at(x, d, z):
        u, v = wall_projection(x, d, z)
        return ox + u, oy + v

    s.append(text(24, 34, 'Væggens syv lag', 'w-title'))
    s.append(group(wall_part(), ox, oy))

    # Mark only the two near borders of the horizontal cutting plane. A on
    # either side identifies the same elevation; there is no panel here.
    trace = [at(x,d,section_z) for x,d in [(-18,0),(267,0),(267,173)]]
    s.append(path('M'+'L'.join(f'{u:.2f} {v:.2f}' for u,v in trace),'w-plane'))
    s.append(text(trace[0][0]-5,trace[0][1]+4,'A','w-a','end'))
    s.append(text(trace[-1][0]+5,trace[-1][1]+4,'A','w-a'))

    # One numbered row in the reading direction. A material gets a point;
    # a cavity gets a span between its real boundaries next to the open edge.
    pins = {
        1: at(20,0,22), 3: at(55,35,30), 4: at(208,37,26),
        5: at(166,102,178), 7: at(267,150,23),
    }
    for n, x, d0, d1 in [(2,48,10,35),(6,267,108,145)]:
        a, b = at(x,d0,-7), at(x,d1,-7)
        s.append(line(*a,*b,'w-span'))
        for u,v in (a,b):
            s.append(line(u,v-4,u,v+4,'w-span'))
        pins[n] = (0.5*(a[0]+b[0]),0.5*(a[1]+b[1]))
    marker_y = 390
    for n, nx in enumerate([82,145,196,322,404,456,511], 1):
        u,v = pins[n]
        if n==4:
            # Stud and infill share one depth zone. Point at the two visible faces.
            ux,vy = at(258,37,24)
            joint_y = marker_y-25
            s.append(path(f'M{u} {v}L{nx} {joint_y}L{ux} {vy}M{nx} {joint_y}V{marker_y-10.8}', 'w-lead'))
            s.append(circle(ux,vy,1.65,INK,''))
        else:
            s.append(line(u,v,nx,marker_y-10.8,'w-lead'))
        if n not in (2,6):
            s.append(circle(u,v,1.65,INK,''))
        s.append(badge(nx,marker_y,n))
    s.append(text(24,395,'INDE','w-side'))
    s.append(text(575,395,'UDE','w-side','end'))
    s.append(line(24,420,576,420,'guide'))

    # True plan from above, turned so one reads layers down the page.
    # Both screen axes change sign relative to the previous plan orientation.
    s.append(text(24,455,'Vandret snit A–A', 'w-head'))
    s.append(text(576,454,'SET OVENFRA','w-side','end'))
    scale, right, top = 1.07, 315, 508
    s.append(text(right-scale*28,490,'INDE','w-side','middle'))
    s.append(text(right-scale*28,705,'UDE','w-side','middle'))
    parts = wall_components()
    components = [c for c in parts if c['z'] < section_z < c['z']+c['h']]
    for c in components:
        px = right - scale*(c['x']+c['w'])
        py = top + scale*c['depth']
        width, height = scale*c['w'], scale*c['d']
        s.append(f'<g data-section-part="{c["id"]}" data-layer="{c["layer"]}">')
        if c['id'].startswith('fibre-'):
            s.append(f'<g transform="translate({px+width} {py}) rotate(90)">'
                     + insulation_rect(0,0,height,width,ident='wall-cut-'+c['id'])+'</g>')
        else:
            fill = 'url(#endgrain)' if c['fill'] in ('url(#timber)','url(#endgrain)') else c['fill']
            s.append(rect(px,py,width,height,fill,'edge' if c['layer'] in (3,5) else 'cut'))
        s.append('</g>')

    # Thin layers have a leader from their exposed end. Each gap is marked in
    # a free bay. No timber beyond the cutting plane appears in this view.
    section_ranges = {
        n: (min(c['depth'] for c in parts if c['layer']==n),
            max(c['depth']+c['d'] for c in parts if c['layer']==n))
        for n in range(1,8)
    }
    for i, label in enumerate(labels, 1):
        d0,d1 = section_ranges[i]
        y0,y1 = top + scale*d0, top + scale*d1
        yy = (y0+y1)/2
        target_y = 499+(i-1)*32
        if i in (2,6):
            # Same x=38 model axis is clear of both service and counterbattens.
            xx = right - scale*38
            s.append(line(xx,y0+1,xx,y1-1,'w-span'))
            for v in [y0+1,y1-1]:
                s.append(line(xx-4,v,xx+4,v,'w-span'))
        elif i==4:
            xx = right+1
            for model_x, offset in [(32,-7),(7,7)]:
                anchor_x = right-scale*model_x
                s.append(line(anchor_x,yy+offset,xx,yy,'w-lead'))
                s.append(circle(anchor_x,yy+offset,1.45,INK,''))
        else:
            xx = right+1
        if i in (2,6):
            s.append(line(xx,yy,323,yy,'guide'))
            xx = 323
        s.append(path(f'M{xx} {yy}H323L346 {target_y}H362','w-lead'))
        s.append(badge(373,target_y,i))
        s.append(text(391,target_y+6,label,'w-label'))
    return ''.join(s)


def samples():
    """Material studies: observed features and own illustrative proportions.

    Separate the fibrous, granular and ribbon-like surfaces. A visible cut
    is a specimen edge, not a technical section symbol or product match.
    """
    from random import Random
    rng=Random(132)
    def ink(d,fill='none',stroke='#455247',width=.85):
        # Keep material lines near 0.10 mm in the actual book-scale figure.
        if width>0:width=max(.45,width)
        return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
    def face(points,fill,width=.85):
        return ink('M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in points)+'Z',fill,width=width)
    def clip(ident,shape,marks):
        return f'<defs><clipPath id="{ident}">{shape}</clipPath></defs><g clip-path="url(#{ident})">{marks}</g>'
    def segment(x1,y1,x2,y2,color='#9a947d',width=.5):
        return ink(f'M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}',stroke=color,width=width)
    # Two columns describe examples, not a full manufacturing flow.
    s=text(30,30,'RÅVARER','micro')+text(330,30,'BYGGEFORMER · EKSEMPLER','micro')
    # WOOD — uneven bark shell and a cut face; rings are not identical ellipses.
    s+=ink('M86 85L183 54Q198 52 209 69L215 91Q214 111 206 119L107 151Z','#b9aa8d',width=.8)
    bark=''
    for i in range(15):
        y=64+i*5.0;x=162-i*5.4
        bark+=ink(f'M{x:.1f} {y:.1f}q13 -6 25 -6l9 -3m-23 9l15 -3m-8 -5l4 -1',stroke=['#8e856e','#a0957c','#797965'][i%3],width=.55)
    bark+=ink('M126 111q15-8 31-9m8-22l17-7M183 102l22-8M106 128l31-10',stroke='#6c7564',width=.65)
    s+=clip('raw-bark','<path d="M86 85L183 54Q198 52 209 69L215 91Q214 111 206 119L107 151Z"/>',bark)
    # Parametric irregular rings on the actual exposed end of the specimen.
    def ring(rx,ry,phase=0):
        pts=[]
        for i in range(65):
            a=2*pi*i/64;v=1+.045*sin(3*a+phase)+.023*cos(7*a-phase)
            pts.append((97+rx*cos(a)*v+ry*sin(a)*.18,117+ry*sin(a)*v))
        return 'M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+'Z'
    s+=ink(ring(28,36),'#e8dec6',width=1.35)
    for i in range(6):s+=ink(ring(4+i*3.8,6+i*4.6,i*.7),stroke='#9b947d',width=.48)
    s+=ink('M73 99l6 2m-6 8l-3 2m9 23l-4 3m29 9l-1 4M117 107l6-2',stroke='#777d69',width=.75)
    # Fine fibreboard: tight, fibrous edge rather than the log's grain.
    top=[(340,116),(362,100),(553,100),(531,116)]
    s+=face(top,'#ede9dd',.65)+face([(531,116),(553,100),(553,123),(531,139)],'#c3c6b7',.75)
    front='M340 116l17-.5 15 .5 18-.3 23 .3 29-.6 24 .6 25-.4 21 .4 19-.5V139l-18-.6-23 .6-28-.4-24 .4-28-.5-22 .5-23-.4-25 .4Z'
    s+=ink(front,'#d9ceb4',width=1.15);marks=''
    for i in range(210):
        x=rng.uniform(339,533);y=rng.uniform(116,140);dx=rng.uniform(1,5);dy=rng.uniform(-1.2,1.2)
        marks+=segment(x,y,x+dx,y+dy,'#9b947e',.32)
    for i in range(45):
        x=rng.uniform(345,540);y=112-(x-340)*.04+rng.uniform(-8,0)
        marks+=segment(x,y,x+4,y-1,'#c1baa5',.35)
    s+=clip('wood-edge',f'<path d="{front}"/>',marks)
    s+=text(55,185,'Træ · stammestykke','small')+text(340,185,'Træfiberplade','small')
    # STRAW — slender harvested stalks laid together; nodes and hollow cuts.
    for x,y,length,angle in [(57,271,142,-14),(64,279,158,-20),(80,287,126,-11),(59,254,147,-7),(92,275,133,-18),(75,262,120,-12),(64,288,153,-15),(101,283,106,-25),(86,256,116,5)]:
        w=rng.uniform(1.8,2.8)
        part=ink(f'M0 0Q{length*.5} -1 {length} 0L{length} {w}Q{length*.5} {w-1} 0 {w}Z','#e1d4ae',width=.6)
        for t in [.3,.7]:
            xx=length*t;part+=ink(f'M{xx} -.45v{w+.8}',stroke='#7b826b',width=.65)
            part+=ink(f'M{xx+1.4} 0v{w}',stroke='#b0a88b',width=.35)
        part+=f'<ellipse cx="0" cy="{w/2}" rx="1.05" ry="{w/2}" fill="#eee7d2" stroke="#57664f" stroke-width=".6"/><ellipse cx="0" cy="{w/2}" rx=".45" ry="{w/2-.45}" fill="#6f775e"/>'
        part+=ink(f'M2 {w*.65}Q{length*.5} {w*.65-1} {length-2} {w*.65}',stroke='#a59d82',width=.25)
        s+=f'<g transform="translate({x} {y}) rotate({angle})">'+part+'</g>'
    # Compressed bale: wavering perimeter and local dense straw around strings.
    upper=[(340+i*8.5,232+rng.uniform(-.9,.9)) for i in range(21)]
    lower=[(340+i*8.5,287+rng.uniform(-1,1)) for i in reversed(range(21))]
    front='M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in upper+lower)+'Z'
    s+=face([(340,232),(362,216),(532,216),(510,232)],'#e7dfc4',.6)
    s+=face([(510,232),(532,216),(532,271),(510,287)],'#b6bda8',.7)
    s+=ink(front,'#dcd0ad',width=.9);marks=''
    for i in range(140):
        x=rng.uniform(338,512);y=rng.uniform(233,289);le=rng.uniform(5,21)
        marks+=ink(f'M{x:.2f} {y:.2f}q{le*.4:.2f} {rng.uniform(-2,2):.2f} {le:.2f} {rng.uniform(-1,1):.2f}',stroke=['#9f997f','#b5ab89','#8e947c'][i%3],width=.38 if i%3 else .5)
    s+=clip('pressed-straw',f'<path d="{front}"/>',marks)
    topmarks=''
    for i in range(46):
        x=rng.uniform(344,525);y=rng.uniform(216,233)
        topmarks+=segment(x,y,x+rng.uniform(4,15),y-.4,'#bbb394',.35)
    s+=clip('bale-top','<path d="M340 232L362 216H532L510 232Z"/>',topmarks)
    # Twine recedes on top; bowed vertical strands indent the straw face.
    for x in [379,469]:
        s+=ink(f'M{x} 287Q{x-1.2} 263 {x+.8} 233L{x+22} 216',stroke='#66725c',width=1.0)
        s+=ink(f'M{x+2} 286Q{x+.8} 263 {x+2.8} 233L{x+24} 216',stroke='#a5aa94',width=.4)
    for i in range(16):
        x=rng.uniform(340,510);y=231 if i%2 else 287
        s+=segment(x-2,y+2,x+4,y-2,'#979e80',.45)
    s+=text(55,322,'Halm · kornstrå','small')+text(340,322,'Halm i balle','small')
    # HEMP — a short stem with peeled bast, a loose tow and angular shives.
    s+=ink('M58 497L63 362Q70 359 77 363L73 497Z','#d5d3b8',width=1)
    s+=ink('M63 362Q68 366 77 363M62 390l13 1M60 445l14 1',stroke='#7e8a70',width=.6)
    s+=ink('M67 371L64 485M72 374L69 491',stroke='#aaa98c',width=.4)
    s+=ink('M77 383Q91 391 98 411L94 412Q90 396 75 394Z','#d7cba7',width=.65)
    for i in range(5):s+=ink(f'M{77+i*.7} {389+i*.4}Q94 {395+i} {102+i*2} {406+i}',stroke='#b1a485',width=.4)
    # Long bast fibres appear as a wispy tow, not nine evenly spaced waves.
    for i in range(37):
        x=132+rng.uniform(0,18);y=373+rng.uniform(0,28);end=227+rng.uniform(-13,5)
        s+=ink(f'M{x:.2f} {y:.2f}C160 {y-8:.2f} 178 {y+7:.2f} {end:.2f} {y+rng.uniform(-11,10):.2f}',stroke=['#b3a88d','#8f927a','#c4b99b'][i%3],width=.38 if i%4 else .55)
    s+=text(181,426,'Lange bastfibre','micro','middle')
    # Irregular woody chips with pale cut sides, avoiding confetti/brick texture.
    for x,y,le,a in [(132,463,21,-12),(159,459,18,17),(184,467,23,-22),(209,457,15,6),(145,478,24,13),(176,484,17,-9),(202,481,20,24)]:
        part=face([(0,0),(le,-.8),(le+1,3.6),(4,6),(1,4)],'#c5b18b',.65)
        part+=ink(f'M2 2L{le-2} 1.3',stroke='#ede6d2',width=.55)
        part+=ink(f'M4 4L{le-4} 2.8',stroke='#9c977a',width=.35)
        s+=f'<g transform="translate({x} {y}) rotate({a})">'+part+'</g>'
    s+=text(181,521,'Skæver · veddele','micro','middle')
    s+=text(55,546,'Hampestængel','small')
    # Fine separate connections only where the raw part branches.
    s+=ink('M99 408H111L124 387H128M69 470H110L124 478H128',stroke='#98a28e',width=.65)
    s+=circle(69,470,1,'#697b62','')
    s+=ink('M244 386H310m-5-3 5 3-5 3M244 478H310m-5-3 5 3-5 3',stroke='#678780',width=.8)
    # The soft mat's ragged edge is drawn with many small irregularities.
    s+=face([(340,375),(360,360),(553,360),(533,375)],'#eee8d8',.55)
    s+=face([(533,375),(553,360),(553,390),(533,405)],'#c6c9b9',.65)
    mat='M340 375l5-1 6 1 4-1 6 1 7-1 6 2 5-1 7 1 5-1 9 1 7-1 9 1 6-1 5 1 6-1 8 1 9-1 9 1 10-1 9 2 9-1 6 1 8-1 7 1 8-1 8 1 6-1 5 1L533 405l-7-1-6 1-5-2-9 1-7-1-9 1-8-1-8 1-7-1-7 1-8-2-8 1-8-1-7 1-7-1-7 2-8-1-8 1-7-1-6 1-8-1-7 1-8-2-6 1-6-1-9 1Z'
    s+=ink(mat,'#ded5bd',width=.7);marks=''
    for i in range(125):
        x=rng.uniform(339,536);y=rng.uniform(373,408);le=rng.uniform(2,8)
        marks+=ink(f'M{x:.2f} {y:.2f}q{le*.4:.2f} -2 {le:.2f} {rng.uniform(-4,3):.2f}',stroke=['#9d9f88','#b9af95','#8d957d'][i%3],width=.32 if i%3 else .45)
    s+=clip('hemp-soft-edge',f'<path d="{mat}"/>',marks)
    topmarks=''
    for i in range(48):
        x=rng.uniform(340,550);y=rng.uniform(360,375)
        topmarks+=ink(f'M{x:.2f} {y:.2f}q4 -2 8 -1',stroke='#c0b79f',width=.3)
    s+=clip('hemp-mat-top','<path d="M340 375L360 360H553L533 375Z"/>',topmarks)
    s+=text(340,426,'Hampefibermåtte','small')
    # Rigid lime-bound shives: particles continue over the broad top face.
    block=''
    top=[(340,459),(360,443),(553,443),(533,459)]
    block+=face(top,'#eee9dd',.55)+face([(533,459),(553,443),(553,483),(533,499)],'#c5c9bb',.65)
    block+=face([(340,459),(533,459),(533,499),(340,499)],'#e1dccb',1.1)
    marks=''
    for i in range(87):
        x=rng.uniform(338,534);y=rng.uniform(459,501);le=rng.uniform(2.2,10);w=rng.uniform(.8,2.4);a=rng.uniform(-60,60)
        part=face([(0,0),(le,-.7),(le-1,w),(2,w+.6)],['#b4ab8e','#c1b698','#a6a58c'][i%3],0)
        if i%4==0:part+=segment(2,.5,le-2,.3,'#888f77',.32)
        marks+=f'<g transform="translate({x} {y}) rotate({a})">'+part+'</g>'
    block+=clip('hemp-block-edge','<rect x="340" y="459" width="193" height="40"/>',marks)
    s+='<g transform="translate(340 0) scale(.82 1) translate(-340 0)">'+block+'</g>'
    s+=text(340,526,'Hamp-kalkblok','small')+text(340,547,'Skæver + kalkmørtel','micro')
    # EELGRASS — narrow, folded ribbons with parallel sides and blunt ends.
    # Each centreline is offset geometrically, preserving actual ribbon width.
    def ribbon(points,w,fill):
        left=[];right=[]
        for i,(x,y) in enumerate(points):
            a=points[max(i-1,0)];b=points[min(i+1,len(points)-1)];dx=b[0]-a[0];dy=b[1]-a[1];ll=(dx*dx+dy*dy)**.5
            nx,ny=-dy/ll*w/2,dx/ll*w/2;left.append((x+nx,y+ny));right.append((x-nx,y-ny))
        out=face(left+right[::-1],fill,.65)
        out+=ink('M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in points),stroke='#a5a58c',width=.28)
        return out
    for i in range(9):
        pts=[];yy=600+i*4.5
        count=[16,18,14,19,15,17,19,14,17][i];startx=53+(i%4)*5
        for j in range(count):
            x=startx+j*9;wave=sin(j*.43+i*.8)*(5+i%3*2);pts.append((x,yy+wave-(j-9)*(i-4)*.6))
        s+=ribbon(pts,1.7+i%3*.55,['#c9c5ae','#ddd7be','#b6b69e'][i%3])
    # A few curled fragments keep the pile loose rather than ruler-straight.
    s+=ribbon([(92,641),(108,635),(120,629),(126,619),(133,611),(148,608),(163,610)],3,'#d0ccb0')
    s+=text(55,681,'Ålegræs · tørre blade','small')
    # Current Søuld forms: visible eelgrass fragments in a compressed matrix.
    # Same illustrative face length; mat/board thickness ratio follows 40/18.
    # Neither texture nor colour is a measured product specification.
    for y,h,ident,name in [(586,25,'sould-mat','Akustikmåtte · 40 mm'),(658,11.25,'sould-board-fr','Akustikplade FR · 18 mm')]:
        x,w,dx,dy=340,190,20,-12
        s+=face([(x,y),(x+dx,y+dy),(x+w+dx,y+dy),(x+w,y)],'#afa58f',.65)
        s+=face([(x+w,y),(x+w+dx,y+dy),(x+w+dx,y+dy+h),(x+w,y+h)],'#7e8473',.75)
        s+=face([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],'#9b9780',1.0)
        topmarks=''
        for i in range(115):
            xx=rng.uniform(x,x+w+dx);yy=rng.uniform(y+dy,y);le=rng.uniform(2,7);angle=rng.uniform(-60,60)
            part=ink(f'M0 0q{le*.5} -.4 {le} .3',stroke=['#666f60','#d3c8a8','#c1b89e'][i%3],width=.5)
            if i%4==0:part+=ink(f'M0 1l{le*.7} -.7',stroke='#e2d8bd',width=.45)
            topmarks+=f'<g transform="translate({xx} {yy}) rotate({angle})">'+part+'</g>'
        top_shape=f'<path d="M{x} {y}L{x+dx} {y+dy}H{x+w+dx}L{x+w} {y}Z"/>'
        s+=clip(ident+'-top',top_shape,topmarks)
        marks=''
        for i in range(155 if h>20 else 90):
            xx=rng.uniform(x,x+w);yy=rng.uniform(y,y+h);le=rng.uniform(1.8,6)
            marks+=ink(f'M{xx:.2f} {yy:.2f}q{le*.4:.2f} -1 {le:.2f} {rng.uniform(-1,1):.2f}',stroke=['#727b65','#d3c7a9','#b6ac94'][i%3],width=.45)
        s+=clip(ident+'-edge',f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/>',marks)
        s+=text(340,635 if h>20 else 692,name,'small')
    s+=text(340,714,'Søuld · til væg og loft','micro')
    return s

def sea_roles():
    """Læsø, 2013. To materialeudsnit og en forstørret, monteret panelkant."""
    from random import Random

    rng = Random(133)
    diagram = ['''<desc>Ved opførelsen blev ålegræs lagt løst i trækassetterne,
        samlet i vandrette, uldomsvøbte bundter på facaden og brugt som fyld i
        loftspaneler. Fra rummet møder man hørstof, stout og fyld i en træramme.</desc>
        <defs><style>
        .ls-title{font:30px Georgia,serif;fill:#283c34}
        .ls-name{font:bold 20px Arial,sans-serif}
        .ls-label{font:18px Arial,sans-serif}
        .ls-note{font:16px Arial,sans-serif}
        .ls-key{font:bold 15px Arial,sans-serif;letter-spacing:1.1px;fill:#526257}
        .ls-leader{stroke:#526257;stroke-width:1.1;fill:none;stroke-linejoin:round}
        </style>
        <linearGradient id="ls-sleeve" x1="0" y1="0" x2="0%" y2="100%">
          <stop offset="0" stop-color="#6d6350"/><stop offset=".35" stop-color="#a09176"/>
          <stop offset=".74" stop-color="#8b7e63"/><stop offset="1" stop-color="#655b4a"/>
        </linearGradient>
        <pattern id="ls-longwood" width="83" height="21" patternUnits="userSpaceOnUse">
          <rect width="83" height="21" fill="#e3d6b7"/><path d="M0 5q20 0 39 1t44 -1 M0 16q25 -2 51 0t32 0"
          stroke="#bcac8c" stroke-width=".65" fill="none"/>
        </pattern>
        <pattern id="ls-weave" width="7" height="5" patternUnits="userSpaceOnUse">
          <rect width="7" height="5" fill="#fbf7e9"/>
          <path d="M1 0v5 M4.5 0v5 M0 2.5h7" stroke="#a79e89" stroke-width=".65"/>
        </pattern></defs>''']

    def ribbons(outline, ident, bounds, count, palette):
        # Short twisted ribbons are spread over each specimen, then clipped to its contour.
        x, y, w, h = bounds
        marks = [f'<clipPath id="{ident}"><path d="{outline}"/></clipPath>',
                 f'<g clip-path="url(#{ident})">']
        for _ in range(count):
            cx, cy = rng.uniform(x, x + w), rng.uniform(y, y + h)
            angle = rng.uniform(0, 180)
            length, bend = rng.uniform(5, 17), rng.uniform(-3, 3)
            width = rng.uniform(.45, 1.05)
            # Build a narrow taper along one bent centreline. An offset
            # upper edge keeps the ribbon slim all the way through a turn.
            marks.append(f'<path transform="translate({cx:.1f} {cy:.1f}) rotate({angle:.0f})" '
                         f'd="M0 0q{length*.37:.1f} {bend:.1f} {length*.58:.1f} {bend*.68:.1f} '
                         f'l{length*.42:.1f} {-bend*.68:.1f} '
                         f'l{-length*.42:.1f} {bend*.68+width:.1f} '
                         f'Q{length*.37:.1f} {bend+width:.1f} 0 0Z" '
                         f'fill="{rng.choice(palette)}"/>')
        return ''.join(marks) + '</g>'

    def leader(points, x, y):
        return path(points, 'ls-leader') + circle(x, y, 1.5, INK, '')

    diagram.append(text(23, 37, 'Det Moderne Tanghus på Læsø', 'ls-title'))
    diagram.append(text(575, 35, '2013', 'ls-key', 'end'))

    # Open cassette seen in the workshop. The front timber rim occludes the fill.
    diagram.append(path('M26 154L85 91H269L210 154Z', 'edge', '#dccaad'))
    for ident, outline in [
        ('ls-bay-left', 'M40 148L90 97H164L115 148Z'),
        ('ls-bay-right', 'M127 148L176 97H255L206 148Z'),
    ]:
        diagram.append(path(outline, 'edge', '#91836b'))
        diagram.append(ribbons(outline, ident, (30, 92, 230, 65), 920,
                               ['#514e40', '#6c624f', '#d7caac', '#bfaf90']))
    diagram.append(path('M26 154H210V179H26Z', 'edge', 'url(#ls-longwood)'))
    diagram.append(path('M210 154L269 91V115L210 179Z', 'edge', '#c1ad8c'))
    diagram.append(path('M26 179H210L269 115', 'edge'))
    diagram.append(text(23, 224, 'Isolering i kassetten', 'ls-name'))
    diagram.append(text(23, 251, 'Afvejet ålegræs ligger løst', 'ls-note'))
    diagram.append(text(23, 273, 'i trærammens kamre.', 'ls-note'))

    # An elevation fragment: long horizontal net sleeves between the larch uprights.
    diagram.append(rect(327, 82, 232, 112, '#665c49', 'edge'))
    for i in range(4):
        y = 84 + 27*i
        top = f'M334 {y+3} Q371 {y-2} 405 {y+1} T484 {y+2} Q516 {y-1} 554 {y+2}'
        outline = top + f' L554 {y+23} Q522 {y+28} 487 {y+24} T408 {y+25} Q366 {y+28} 334 {y+23}Z'
        diagram.append(path(outline, 'edge', 'url(#ls-sleeve)'))
        diagram.append(ribbons(outline, f'ls-net-{i}', (334, y, 220, 27), 285,
                               ['#625a49', '#cebea0', '#c2b292', '#706450']))
        diagram.append(f'<g clip-path="url(#ls-net-{i})">')
        for j in range(15):
            x = 329 + 16*j + (i%2)*4
            diagram.append(f'<path d="M{x} {y}q-3 6 -1 13q3 9 1 15 M{x-1} {y+13}q5 5 10 2q4 -3 6 -2" '
                           'fill="none" stroke="#473f35" stroke-width="1.65"/>')
        diagram.append('</g>')
    for x in [324, 554]:
        diagram.append(rect(x, 80, 10, 116, 'url(#timber)', 'edge'))
    diagram.append(text(322, 224, 'Beklædning mod vejret', 'ls-name'))
    diagram.append(text(322, 251, 'På facaden ligger bundterne', 'ls-note'))
    diagram.append(text(322, 273, 'vandret i strikkede uldnet.', 'ls-note'))

    diagram.append(line(23, 306, 576, 306, 'guide'))
    diagram.append(text(23, 349, 'Polstring i loftet', 'ls-title'))
    diagram.append(text(23, 379, 'SNIT VED PANELKANT', 'ls-key'))

    # Local section, room below. The right edge crops the same panel through all its layers.
    # The lower face of the cross-batten shares the frame datum (y=544).
    diagram.append(rect(63, 467, 46, 77, 'url(#endgrain)', 'cut'))
    outline = 'M109 467H347L342 487L350 499L342 514L347 530V544H109Z'
    diagram.append(path(outline, 'edge', '#c1b59c'))
    diagram.append(ribbons(outline, 'ls-padding', (103, 460, 250, 92), 910,
                           ['#887f68', '#f0e5cd', '#a1957c', '#a99c84']))
    diagram.append(rect(198, 522, 39, 22, 'url(#endgrain)', 'cut'))

    # Both textile bands turn around the edge, with neither a void nor a backing board.
    diagram.append(path('M56 496H63V542Q63 544 65 544H347V551H61Q56 551 56 546Z', 'edge', '#77867a'))
    diagram.append(path('M48 496H56V546Q56 551 61 551H347V560H60Q48 560 48 548Z', 'edge', 'url(#ls-weave)'))
    diagram.append(path('M71 507H47V515H69', 'edge'))

    diagram.append(text(40, 427, 'Træramme', 'ls-label'))
    diagram.append(leader('M86 435V481', 86, 481))
    diagram.append(text(168, 427, 'Nedfældet tværliste', 'ls-label'))
    diagram.append(leader('M217 435V531', 217, 531))

    diagram.append(leader('M309 486H388', 309, 486))
    diagram.append(text(399, 492, 'Tørret ålegræs', 'ls-label'))
    diagram.append(leader('M330 547.5H357L380 529H388', 330, 547.5))
    diagram.append(text(399, 535, 'Stout', 'ls-label'))
    diagram.append(text(399, 556, 'Inderstof', 'ls-note'))
    diagram.append(leader('M330 555.5H357L381 581H388', 330, 555.5))
    diagram.append(text(399, 587, 'Lyst hørstof', 'ls-label'))
    diagram.append(text(399, 608, 'Synligt fra rummet', 'ls-note'))

    diagram.append(leader('M47 511H32V571', 47, 511))
    diagram.append(text(23, 596, 'Hæftning på siden', 'ls-note'))
    diagram.append(text(205, 591, 'RUMSIDE', 'ls-key'))
    diagram.append(line(23, 639, 576, 639, 'guide'))
    diagram.append(text(23, 670, 'Tværlisten holder fyldet og flugter med trærammen.', 'ls-label'))
    diagram.append(text(23, 697, 'Begge stoffer spændes om kanten og hæftes i træet.', 'ls-label'))
    return ''.join(diagram)

# Measured across each drawn layer. The third conductivity is a teaching assumption.
THERMAL_CASES = (
    ('Gutex Thermoflex', 180, 0.036, 5.00),
    ('Samme måtte, tyndere', 120, 0.036, 3.30),
    ('Tænkt materiale, samme tykkelse', 180, 0.045, None),
)

def thickness():
    diagram = ["""<style>
        .th-title{font:32px Georgia,serif}.th-subtitle{font:24px Georgia,serif}
        .th-label{font:17px Arial,sans-serif}.th-name{font:16px Arial,sans-serif}
        .th-value{font:22px Arial,sans-serif}.th-result{font:bold 22px Arial,sans-serif}
        .th-formula{font:29px Georgia,serif}.th-head{font:bold 15px Arial,sans-serif}
        .th-rule{fill:none;stroke:#8b968c;stroke-width:.8}
    </style>"""]
    diagram += [text(23, 41, 'Isoleringens varmemodstand', 'th-title'),
                text(23, 73, 'Et lag træfiberisolering · Gutex Thermoflex', 'th-label')]
    diagram += [line(48, 140, 48, 113, 'guide'), line(248, 140, 248, 113, 'guide'),
                dim(48, 120, 248, 120, '180 mm', 148, 108),
                insulation_rect(48, 143, 200, 76, ident='th-snit'),
                line(23, 181, 272, 181, 'flow'),
                text(23, 247, 'Varm side', 'th-label'),
                text(272, 247, 'Kold side', 'th-label', 'end')]
    diagram += [text(304, 121, 'Tykkelse, d', 'th-label'),
                text(304, 154, '180 mm = 0,180 m', 'th-value'),
                text(304, 196, 'Deklareret varmeledningsevne', 'th-label'),
                '<text x="304" y="230" class="th-value">λ<tspan dy="5" font-size="14">D</tspan><tspan dy="-5"> = 0,036 W/(m·K)</tspan></text>',
                line(23, 274, 578, 274, 'th-rule'),
                text(23, 311, 'Tykkelse delt med varmeledningsevne', 'th-subtitle'),
                text(23, 356, 'R = d / λ =', 'th-formula'),
                text(262, 337, '0,180 m', 'th-value', 'middle'),
                line(182, 346, 342, 346),
                text(262, 372, '0,036 W/(m·K)', 'th-value', 'middle'),
                text(365, 356, '= 5,00 m²·K/W', 'th-formula'),
                line(23, 389, 578, 389, 'th-rule'),
                text(23, 433, 'Hvad sker der, når ét tal ændres?', 'th-subtitle'),
                text(23, 478, 'Lagtykkelse', 'th-head'),
                text(265, 478, 'λ i W/(m·K)', 'th-head'),
                text(406, 478, 'Beregnet R i m²·K/W', 'th-head')]
    for index, (label, mm, conductivity, declared) in enumerate(THERMAL_CASES):
        y = 510 + index * 74
        resistance = mm / 1000 / conductivity
        width = mm * .60
        sample_fill = 'url(#fibre)' if declared is not None else '#d5dbd1'
        result = f'{resistance:.2f}'.replace('.', ',')
        if abs(round(resistance, 2) - resistance) > .000001:
            result = '≈ ' + result
        diagram += [text(23, y, label, 'th-name'),
                    rect(23, y+11, width, 15, sample_fill, 'edge'),
                    text(34+width, y+26, f'{mm} mm', 'th-label'),
                    text(265, y+26, f'{conductivity:.3f}'.replace('.', ','), 'th-value'),
                    rect(406, y+11, resistance*20, 15, '#486458', ''),
                    text(580, y+26, result, 'th-result', 'end')]
    return ''.join(diagram)

def air():
    # The upper cuts are local to the same membrane. Both show a possible
    # left-to-right gradient; only the second cut has a physical opening.
    art = ["""<style>
        .air-title{font:31px Georgia,serif}.air-sub{font:24px Georgia,serif}
        .air-note{font:16px Arial,sans-serif}.air-view{font:bold 16px Arial,sans-serif}
        .air-tag{font:bold 15px Arial,sans-serif;fill:#fffdf5}
        .air-leader{fill:none;stroke:#49594f;stroke-width:.85}
        .air-membrane{stroke:#714a3a;stroke-width:1.35}
        .air-contact{stroke:#293c34;stroke-width:1.55}
    </style>"""]
    membrane, flange, rubber, sheath = '#ddbbab', '#dce7dc', '#51615a', '#edece2'
    art += [text(22, 38, 'To veje for vanddamp', 'air-title'),
            text(22, 85, 'Dampdiffusion', 'air-sub'),
            text(22, 112, 'Fra højere til lavere damptryk.', 'air-note'),
            text(317, 85, 'Luftlækage', 'air-sub'),
            text(317, 112, 'Fra højere til lavere lufttryk.', 'air-note'),
            line(298, 73, 298, 268, 'guide')]
    art += [rect(143, 135, 8, 102, membrane, 'air-membrane')]
    for y in (159, 189, 219):
        art.append(line(49, y, 246, y, 'flow dash'))
    art += [rect(437, 135, 8, 33, membrane, 'air-membrane'),
            rect(437, 209, 8, 28, membrane, 'air-membrane'),
            rect(362, 184, 164, 15, sheath, 'cut'),
            path('M347 153C387 153 394 176 427 176H466C493 176 510 164 548 164', 'flow'),
            text(22, 266, 'Gennem en ubrudt membran.', 'air-note'),
            text(317, 266, 'Med luften i spalten ved kablet.', 'air-note'),
            line(22, 292, 577, 292, 'guide'),
            text(22, 338, 'Tætning om ét kabel', 'air-title'),
            text(22, 367, 'Udsnit af væggens lufttætte lag (3 på side 9).', 'air-note'),
            text(37, 402, 'Set fra rummet', 'air-view'),
            text(320, 402, 'Snit langs kablet', 'air-view')]

    # Front and section correspond. The elastic centre grips the sheath.
    # The surrounding self-adhesive field bonds flat to the membrane.
    cy = 502
    art += [rect(36, 420, 220, 164, membrane, 'edge'),
            rect(78, cy-66, 132, 132, flange, 'air-contact', rx=5),
            circle(144, cy, 31, rubber, 'edge'),
            circle(144, cy, 12, sheath, 'air-contact'),
            circle(144, cy, 9.5, '#b8c2bb', 'rear')]
    for top, bottom in [(420, cy-22), (cy+22, 584)]:
        art.append(rect(432, top, 8, bottom-top, membrane, 'air-membrane'))
    for top, bottom in [(cy-66, cy-31), (cy+31, cy+66)]:
        art.append(rect(424, top, 8, bottom-top, flange, 'air-contact'))
        art.append(rect(430, top, 2, bottom-top, '#53695e', ''))
    for top, bottom in [(cy-31, cy-12), (cy+12, cy+31)]:
        art.append(rect(424, top, 8, bottom-top, rubber, 'air-contact'))
    art += [rect(333, cy-12, 214, 24, sheath, 'cut'),
            rect(334, cy-9.5, 212, 19, '#b8c2bb', 'rear')]

    def letter(x, y, symbol):
        return circle(x, y, 10.5, INK, '') + text(x, y+5, symbol, 'air-tag', 'middle')

    for mark, x, y, route, tipx, tipy in [
            ('A', 53, 467, 'M64 467H97L135.5 493.5', 135.5, 493.5),
            ('B', 239, 551, 'M228 551H193', 193, 551),
            ('A', 358, 455, 'M369 455H394L427 490', 427, 490),
            ('B', 505, 449, 'M494 449H432', 432, 449)]:
        art += [path(route, 'air-leader'), circle(tipx, tipy, 2, INK, ''), letter(x, y, mark)]
    art += [letter(33, 620, 'A'), text(55, 626, 'Gummiet slutter tæt om kabelkappen.', 'air-note'),
            letter(33, 655, 'B'), text(55, 661, 'Klæbeflangen hæfter hele vejen rundt på membranen.', 'air-note'),
            text(22, 703, 'Princip efter KAFLEX mono. Lagtykkelserne er forstørret.', 'air-note')]
    return ''.join(art)

def rain():
    # Coordinates are common to both views. The section cuts the field
    # between battens. Its two water tracks converge on the same flashing.
    art = ['''<defs><style>
      .foot-title{font:31px Georgia,serif}.foot-head{font:24px Georgia,serif}
      .foot-label{font:16px Arial,sans-serif}.foot-key{font:bold 16px Arial,sans-serif}
      .foot-note{font:15px Arial,sans-serif}.foot-cut{stroke:#293c34;stroke-width:2.35;stroke-linejoin:round}
      .foot-metal{stroke:#293c34;stroke-width:1.65;stroke-linejoin:round;stroke-linecap:round}
      .foot-edge{stroke:#526157;stroke-width:1.1;stroke-linejoin:round}
      .foot-grain{stroke:#b0a891;stroke-width:.45;stroke-linecap:round}
      .foot-hatch{stroke:#8b8977;stroke-width:.62;stroke-linecap:round}
      .foot-batt{stroke:#7e806f;stroke-width:.78;stroke-linejoin:round}
      .foot-leader{stroke:#667169;stroke-width:.72;stroke-linejoin:round}
      .foot-water{stroke:#28667e;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
      .foot-air{stroke:#576355;stroke-width:1.8;stroke-dasharray:5 3.8;stroke-linecap:butt}
    </style>
    <marker id="foot-water-head" viewBox="0 0 10 10" refX="8" refY="5" orient="auto" markerWidth="4.3" markerHeight="4.3">
      <path d="M0 0L10 5 0 10Z" fill="#28667e"/></marker>
    <marker id="foot-air-head" viewBox="0 0 10 10" refX="8" refY="5" orient="auto" markerWidth="5.6" markerHeight="5.6">
      <path d="M1 1L8 5 1 9" fill="none" stroke="#576355" stroke-width="1.7"/></marker>
    <clipPath id="foot-batt-field"><rect x="3" y="0" width="115" height="126"/></clipPath>
    <clipPath id="foot-sole"><rect x="0" y="126" width="118" height="23"/></clipPath>
    <clipPath id="foot-socket"><rect x="0" y="152" width="136" height="46"/></clipPath>
    <clipPath id="foot-inlet-view"><rect x="0" y="0" width="330" height="160"/></clipPath></defs>''']
    # Conventional batt symbol: a single returning strand, diagonal runs
    # with a rounded turn at each long boundary. Crop it at the sole plate.
    from math import asin, atan2, hypot
    left, right, pitch = 3.8, 117.2, 32
    radius = pitch / 2
    run = right - left - 2 * radius
    # Common inner tangents give smooth joins to each return. Successive
    # circles on one boundary touch; overlapping arcs would add tiny eyes.
    theta = asin(2 * radius / hypot(run,radius)) - atan2(radius,run)
    end_inset = radius * (1 + sin(theta))
    rise = radius * cos(theta)
    a, b = left + end_inset, right - end_inset
    centre = -2 * pitch
    loop = [f'M{a:.3f} {centre+rise:.3f}']
    while centre < 126 + pitch:
        r = centre + pitch / 2
        loop += [f'L{b:.3f} {r-rise:.3f}A{radius} {radius} 0 1 1 {b:.3f} {r+rise:.3f}']
        centre += pitch
        loop += [f'L{a:.3f} {centre-rise:.3f}A{radius} {radius} 0 1 0 {a:.3f} {centre+rise:.3f}']
    # Draw timber surfaces and grain first, with the cut edges above them.
    cladding = [(175,0),(194,0),(194,112),(175,108)]
    geom = [rect(0,126,118,23,WOOD,''), poly(cladding,WOOD,''),
            '<g clip-path="url(#foot-sole)">']
    # Sole plate runs across the cut. Arc fragments represent end grain.
    for r in range(7,150,12):
        geom.append(path(f'M{54-r} 177A{r} {r*.68} 0 0 1 {54+r} 177','foot-grain'))
    geom.append('</g>')
    for x,bow in [(179,1.3),(184,-1.7),(190,1)]:
        geom.append(path(f'M{x} 1C{x+bow} 28 {x-bow*2} 61 {x+.5} 105','foot-grain'))
    geom += [rect(0,0,3,126,'#b89586',''), rect(3,0,115,126,FIBRE,''),
             '<g clip-path="url(#foot-batt-field)">',path(''.join(loop),'foot-batt'),'</g>',
             path('M0 0V126M3 0V126M118 0V126','foot-edge'),
             rect(0,126,118,23,'none','foot-cut'),rect(0,149,118,3,INK,''),
             rect(0,152,136,46,'#e1e4dc',''),
             '<g clip-path="url(#foot-socket)">']
    # Restrained cut hatching on the mineral plinth. The bottom is cropped.
    for x in range(-49,147,10):
        geom.append(path(f'M{x} 198l46-46','foot-hatch'))
    geom += ['</g>',path('M0 198V152H136V198','foot-cut'),
             # Metal upright slips behind the wind barrier above the sill.
             path('M118.8 87V139L216 157V169L220 172','foot-metal'),
             poly([(118,0),(126,0),(126,115),(119.7,115),(119.7,87),(118,87)],'#c8d0c2','foot-edge'),
             # Vertical timber cladding: cut parallel to the grain; slight
             # outward fall of its bottom face gives a free outer edge.
             poly(cladding,'none','foot-cut')]
    art += ['<defs><g id="foot-materials">',''.join(geom),'</g></defs>']

    def arrow(d,cls,head):
        return f'<path d="{d}" class="{cls}" fill="none" marker-end="url(#{head})"/>'

    art += [text(22,37,'Facadefoden i snit','foot-title'),
            text(22,66,'Lodret snit mellem to facadelægter. Ude er til højre.','foot-label'),
            line(22,82,578,82,'guide'),
            text(22,115,'Vandets vej','foot-head')]
    # Two accessible tracks along exposed surfaces. The exterior track
    # drops onto the flashing before the common, free lip outside the plinth.
    runoff = [
        '<use href="#foot-materials"/>',
        path('M128.5 9V113Q128.5 116 125.8 119L122.5 135.3L219 153.5V167.4L223.5 170.8','foot-water'),
        arrow('M223.5 170.8V183','foot-water','foot-water-head'),
        path('M197.5 14V145.5Q197.5 149.7 201 150.1','foot-water'),
        arrow('M128.5 29V51','foot-water','foot-water-head'),
        arrow('M197.5 33V55','foot-water','foot-water-head'),
        path('M223.5 189q-3.9 5.2-3.9 7.5a3.9 3.9 0 0 0 7.8 0q0-2.3-3.9-7.5Z','foot-edge','#91b6be'),
    ]
    art += [group(''.join(runoff),31,167,1.23)]
    # Locate exterior functions directly above their section positions.
    art += [text(31,146,'Blød isolering','foot-label'),line(96,151,96,164,'foot-leader')]
    for x,n in [(181.1,5),(216.1,6),(258,7)]:
        art += [circle(x,140,10.2,'#faf9f3','foot-edge'),text(x,145,str(n),'foot-key','middle'),
                line(x,152,x,164,'foot-leader')]
    art += [text(337,156,'5  Vindspærre','foot-key'),
            text(337,181,'6  Facadehulrum','foot-key'),
            text(337,206,'7  Regnskærm','foot-key'),
            text(337,254,'Vand på begge sider af','foot-label'),
            text(337,276,'regnskærmen mødes på','foot-label'),
            text(337,298,'inddækningen med fald.','foot-label'),
            path('M303 378H325','foot-leader'),
            text(337,383,'Fri drypkant','foot-key'),
            line(22,435,578,435,'guide'),
            text(22,473,'Luftens vej','foot-head'),
            text(22,500,'Forstørret udsnit af samme åbning.','foot-label')]
    # A true crop of the same model. Keep the dashed arrow continuous
    # from outside through the mouth to a point inside the clear cavity.
    inlet = ['<use href="#foot-materials"/>',
             arrow('M251 127H166Q149 127 149 110V66','foot-air','foot-air-head')]
    # Top left of crop is (61,56) in the geometry above.
    scale=1.58
    air_view = group(''.join(inlet),-61*scale,-56*scale,scale)
    art += [group('<g clip-path="url(#foot-inlet-view)">'+air_view+'</g>',22,522),
            text(368,556,'Udeluft ind under','foot-key'),
            text(368,578,'brættet','foot-key'),
            text(368,616,'Over inddækningen og','foot-label'),
            text(368,638,'op i facadehulrummet.','foot-label'),
            text(22,710,'Åbningen er vist fri. Net og friareal vælges ved projektering.','foot-note')]
    return ''.join(art)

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
    One assembled wall is progressively cut back across its width. This
    shows the layers, and keeps the real cladding and service voids.
    """
    # Cover-only oblique parallel view. The depth vector is in the
    # projection kernel, so all overlap tests still use true geometry.
    def project(x,d,z):return .93*x+.69*d,.22*x-.34*d-z
    faces=[]
    def face(coords,fill,weight,edge_weights=None):
        pts=[project(*v) for v in coords]
        qs=[(.69/.93)*x-d+(.34+.22*.69/.93)*z for x,d,z in coords]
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
            # Fibres on the exposed surface of the batt. Short unequal
            # strokes leave the face distinct from both gypsum and wood.
            from random import Random
            rng=Random(136)
            fine=[];dark=[]
            for n in range(round(w*h/104)):
                xx=x+rng.uniform(6,w-6); zz=z+rng.uniform(6,h-6)
                dx=rng.uniform(-4,4); dz=rng.uniform(1.7,4.7)
                p=project(xx-dx,d,zz-dz)
                q=project(xx+rng.uniform(-2,3),d,zz+rng.uniform(-1,1))
                r=project(xx+dx,d,zz+dz)
                (dark if n%4==0 else fine).append(
                    'M%.2f %.2fQ%.2f %.2f %.2f %.2f'%(*p,*q,*r))
            faces[-1]['details']=[(''.join(fine),'#b2a488',.68),(''.join(dark),'#a19170',.94)]
        if fill==WOOD and h>3*w:
            curves=[]
            for frac in [.28,.72]:
                xx=x+w*frac
                pts=[project(xx,d,z+4),project(xx-1,d,z+h*.35),project(xx+1,d,z+h*.6),project(xx,d,z+h-4)]
                curves.append('M'+f'{pts[0][0]:.3f} {pts[0][1]:.3f}'+'C'+' '.join(f'{u:.3f} {v:.3f}' for u,v in pts[1:]))
            faces[-1]['details']=[(''.join(curves),'#af9975',.7)]
        side='#cdbf9e' if fill==WOOD else '#dedfcf' if fill==FIBRE else fill
        top='#f0e7d2' if fill==WOOD else fill
        face([(x+w,d,z),(x+w,d+dd,z),(x+w,d+dd,z+h),(x+w,d,z+h)],side,weight*.65)
        face([(x,d,z+h),(x+w,d,z+h),(x+w,d+dd,z+h),(x,d+dd,z+h)],top,weight*.7)
        if fill==WOOD:
            # The geometry decides whether the surface exposes long grain
            # or end grain. Timber uprights and rails run at right angles.
            def top_point(xx,dt):
                return '%.2f %.2f'%project(x+xx,d+dt,z+h)
            marks=[]
            if w>3*dd:
                for t,p,q in [(.21,.02,.69),(.34,.26,.95),(.63,.08,.82),(.78,.45,.95)]:
                    marks.append('M'+top_point(w*p,dd*t)+'C'+top_point(w*.39,dd*(t-.055))+' '+top_point(w*.63,dd*(t+.042))+' '+top_point(w*q,dd*t))
            elif h>3*w and dd>=10:
                for j in range(5):
                    level=dd*(j+.8)/6
                    marks.append('M'+top_point(1.0,level)+'Q'+top_point(w*.5,level+dd*.10)+' '+top_point(w-1.0,level+dd*.02))
                side_marks=[]
                for fraction in [.18,.37,.57,.79]:
                    def side_point(dep,height):
                        return '%.2f %.2f'%project(x+w,d+dep,z+height)
                    dep=dd*fraction
                    side_marks.append('M'+side_point(dep,h*.075)+'C'+side_point(dep+1.6,h*.32)+' '+side_point(dep-1.9,h*.61)+' '+side_point(dep+.2,h*.94))
                faces[-2]['details']=[(''.join(side_marks),'#a18c6c',.66)]
            if marks:faces[-1]['details']=[(''.join(marks),'#ab9472',.74)]
        if fill==FIBRE:
            # A few fibres on the exposed horizontal cut identify the same
            # infill and keep the shoulder from reading as a solid shelf.
            marks=[]
            for frac in [.18,.39,.61,.82]:
                xx=x+w*frac
                pts=[project(xx,d+5,z+h),project(xx+2,d+dd*.35,z+h),project(xx-2,d+dd*.65,z+h),project(xx+1,d+dd-5,z+h)]
                marks.append('M'+f'{pts[0][0]:.3f} {pts[0][1]:.3f}'+'C'+' '.join(f'{u:.3f} {v:.3f}' for u,v in pts[1:]))
            faces[-1]['details']=[(''.join(marks),'#a7a995',.8)]

    k=.4;thickness=19;breadth=150;pitch=125
    sn=thickness/pitch;cs=(1-sn*sn)**.5
    A=(0,0);B=(breadth*sn,breadth*cs)
    C=(B[0]+thickness*cs,B[1]-thickness*sn)
    D=(thickness*cs,-thickness*sn)
    H=(3*pitch+B[1])*k
    # All interfaces touch at their real relative depths. The exposed
    # widths are graphic cuts through one continuous envelope sample.
    facade=C[0]*k; wind_width=224; frame_width=327; W=474
    structure=facade+13;inside=structure+72
    block(0,facade+10,0,wind_width,3,H,'#afc0af',1.22)
    for x in [0,71,143]:
        block(x,facade,0,15,10,H,WOOD,1.56)
    for x in [0,frame_width-18]:
        block(x,structure,0,18,72,H,WOOD,1.8)
    for zz in [0,H-18]:
        block(18,structure,zz,frame_width-36,72,18,WOOD,1.8)
    block(18,structure,18,frame_width-36,72,H-36,FIBRE,1.18)
    service_depth=18
    block(0,inside+.8+service_depth,0,W,4,H,'#eee9d9',1.05)
    for x in [10,107,230,407]:
        block(x,inside+.8,0,16,service_depth,H,WOOD,1.1)
    block(0,inside,0,365,.8,H,'#bc896d',1.35)
    # The exterior is four plain rectangular boards in actual contact.
    batten=C[0]*k
    # A separate starter packer supports the first board's inclination.
    # It is in front of the battens, not across the ventilation cavity.
    z1,z2=0,10
    rear=lambda z:(thickness/cs+z/k*sn/cs)*k
    pack=[(rear(z1),z1),(rear(z2),z2),(batten,z2),(batten,z1)]
    face([(181,d,z) for d,z in pack],'#cdbf9e',1.3)
    face([(0,*pack[1]),(181,*pack[1]),(181,*pack[2]),(0,*pack[2])],'#f0e7d2',.8)
    # Graphic free end beyond the datum x=0 of the framing and battens.
    # The small overhang belongs to the cover specimen.
    free_end=-16
    for course,right in enumerate([181,181,155,120]):
        # A stepped graphic cut keeps the ventilation battens in view.
        z0=course*pitch*k
        def v(x,d,z):return (x,d*k,z0+z*k)
        # Each end is a rectangle in its own inclined plane: no tongue,
        # groove, rebate or taper. The lap is created by assembly alone.
        board_colors=['#c49b71','#d0a77c','#d6ae81','#cba077']
        face([v(free_end,*A),v(right,*A),v(right,*B),v(free_end,*B)],
             board_colors[course],1.45,[2.65,2.1,1.0,1.75])
        def on_board(xx,level):
            return project(*v(xx,B[0]*level,B[1]*level))
        def point(pair):return '%.2f %.2f'%pair
        # The grain follows each face to its sawn end. One knot disrupts
        # the grain locally; saw strokes and a few checks read at book size.
        grain=[];saw=[];checks=[]
        for j in range(7):
            level=.085+j*.125
            start=free_end+(right-free_end)*((j*13+course*7)%27)/100
            stop=right*(.70+((j*7+course*3)%29)/100)
            pts=[]
            for n in range(17):
                xx=start+(stop-start)*n/16
                wave=.022*sin(xx/38+course*1.7+j*.32)+.013*sin(xx/17+j*.48)
                center=[.25,.62,.40,.77][course]*right
                wave+=.061*(1 if level>.44 else -1)/(1+((xx-center)/(18+course*2))**2)
                pts.append(point(on_board(xx,level+wave)))
            grain.append('M'+'L'.join(pts))
        if course==1:
            for radius,depth in [(12,.048),(5,.023)]:
                cx=.62*right
                p=[on_board(cx-radius,.5),on_board(cx-3,.5+depth*1.4),
                   on_board(cx+radius-5,.5+depth),on_board(cx+radius,.5),
                   on_board(cx+radius-4,.5-depth),on_board(cx-5,.5-depth*1.4),on_board(cx-radius,.5)]
                checks.append('M'+point(p[0])+'C'+' '.join(map(point,p[1:4]))+'C'+' '.join(map(point,p[4:])))
        for j in range(21):
            xx=free_end+2+(j*.61803399+course*.225)%1*(right-free_end-5)
            level=.13+((j*7+course*3)%13)*.055
            saw.append('M'+point(on_board(xx,level))+'L'+point(on_board(xx+.65,level+.105)))
        # A fine, warm contact shadow lies on the lower board immediately
        # beneath the next projecting course, within the actual overlap.
        if course<3:
            end=[181,155,120][course]
            seam_level=pitch/(breadth*cs)
            shadow='M'+point(on_board(free_end,seam_level-.025))+'L'+point(on_board(end,seam_level-.025))
            checks.append(shadow)
        faces[-1]['details']=[(''.join(grain),'#946e49',.68),
                              (''.join(saw),'#b18c64',.57),
                              (''.join(checks),'#856247',1.0)]
        face([v(free_end,*B),v(right,*B),v(right,*C),v(free_end,*C)],'#e4c399',1.05)
        face([v(right,*a) for a in [A,B,C,D]],'#a78562',2.2,[2.1,1.15,1.35,2.15])
        # Trace selected rings across the small rectangular cut face.
        rings=[]
        for j in range(8):
            f=(j+.6)/8.6
            point_at=lambda u,t:project(*v(right,B[0]*t+D[0]*u,B[1]*t+D[1]*u))
            rings.append('M'+point(point_at(.07,f))+'Q'+point(point_at(.48,f+.032))+' '+point(point_at(.94,f+.01)))
        faces[-1]['details']=[(''.join(rings),'#725d46',.76)]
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
    for f,opens in zip(faces,visible):s+=opens+poly(f['points'],f['fill'],'')+f['close']
    for f,opens in zip(faces,visible):
        for d,color,width in f.get('details',[]):
            s+=opens+f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/> '+f['close']
    # One hierarchy for long seams, true end cuts and quiet return edges.
    for i in sorted(range(len(faces)),key=lambda i:max(e[2] for e in faces[i]['edges'])):
        f=faces[i];s+=visible[i]
        for weight in sorted(set(e[2] for e in f['edges'])):
            d=''.join(f'M{a[0]:.3f} {a[1]:.3f}L{b[0]:.3f} {b[1]:.3f}' for a,b,w in f['edges'] if w==weight)
            s+=f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{weight}" stroke-linejoin="round" stroke-linecap="round"/>'
        s+=f['close']
    return s

DRAWINGS=[('01-proever.svg','Genkendelige råvarestudier og eksempler på former',samples),('02-laesoe.svg','Ålegræs som isolering, beklædning og polstring i Det Moderne Tanghus, 2013',sea_roles),('03-vaeggen.svg','Væggens syv lag fra inde til ude i rumtegning og vandret snit A–A',wall),('04-tykkelsen.svg','Isoleringens varmemodstand ved tre kombinationer af tykkelse og varmeledningsevne',thickness),('05-luften.svg','Dampdiffusion, luftlækage og kabelmanchettens to tætte forbindelser',air),('06-regnen.svg','Facadefoden i snit. To vandveje mod fri drypkant og udeluft ind bag beklædningen',rain),('07-forsoeget.svg','Forsøgsprøve og indbygget materiale',laboratory),('08-lukningen.svg','Samme leverance gennem byggeforløbet',closing),('09-branden.svg','Prøve, beklædning og samlet bygningsdel',fire),('10-lyden.svg','Lydens vej i to arkitektoniske planer',sound),('11-kulstoffet.svg','Kulstoflager og separate beregningsmoduler',carbon),('12-landskabet.svg','Landskab, råvarestrømme og en konkret vare',landscape),('13-skruen.svg','Frigørelse og genmontage vinkelret på facaden',screw),('14-maengden.svg','Målsat forside og snit af samme regneprøve',quantity)]

def save(name,title,body,viewbox='0 0 600 720'):
    (OUT/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title>{DEFS}{body}</svg>')

if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    save('00-omslag.svg','Samlet vægprøve i snit fra ru klinkbrædder til indvendig beklædning','<rect x="-32" y="-265" width="572" height="389" fill="#273c34"/>'+cover_wall(),'-32 -265 572 389')
    for filename,title,drawing in DRAWINGS:save(filename,title,drawing())
    geometry={'unit':'m','status':'Geometrisk regneprøve, ikke statisk dimensioneret','width':1,'height':1,'timber_cross_section':[.045,.18],'members':[{'count':2,'length':1},{'count':2,'length':.91}],'timber_length':3.82,'timber_volume':.030942,'insulation_volume':.149058,'face_area_before_overlaps':1,'excluded':['Fastgørelser','Øvrige lag','Overlap','Indkøb og spild'],'thermal_reading_example':{'product':'Gutex Thermoflex','edition':'2026-08','lambda_D_W_mK':.036,'thickness_m':.180,'R_D_m2K_W':5,'scope':'Kun homogent lag, ikke væggens U-værdi'}}
    geometry['thermal_reading_example']['comparison_cases'] = [
        {'label': label, 'thickness_mm': mm, 'conductivity_W_mK': conductivity,
         'conductivity_basis': 'Gutex Thermoflex, deklareret' if declared is not None else 'Regneantagelse',
         'calculated_R_m2K_W': mm / 1000 / conductivity, 'declared_R_D_m2K_W': declared}
        for label, mm, conductivity, declared in THERMAL_CASES
    ]
    (OUT.parent/'geometri.json').write_text(json.dumps(geometry,ensure_ascii=False,indent=2)+'\n')
