"""Neon Cat B02. Run with CadQuery 2.7. Units mm, +Y up, +Z toward player.
Generate fabrication meshes in bed orientation, an assembled STEP and a fit report.
Set NEON_VIEW=1 for optional view meshes. See README for the limits of this prototype.
"""
import cadquery as c, os, itertools, json
from pathlib import Path
out=Path(__file__).resolve().parents[1]
for folder in ['model','print']: (out/folder).mkdir(exist_ok=True)
W,H,D,R=56,80,26,8
wall,face,seam=1.8,1.8,12.5
screen_y, module_y, key_y=14,10.5,-22.5
pitch=13
keys=[(x,key_y) for x in (-pitch,0,pitch)]
bolts=list(itertools.product([-22,22],[-34,34]))
lcd=list(itertools.product([-13,13],[module_y-20,module_y+20]))
carrier=[(-21,key_y),(21,key_y)]
pilot=1.7
inner=D-face
def rect(w,h,r,z,t,x=0,y=0):
 p=c.Workplane('XY').rect(w,h).extrude(t)
 if r:p=p.edges('|Z').fillet(r)
 return p.translate((x,y,z))
def cyl(d,z,t,x=0,y=0):
 return c.Workplane('XY').circle(d/2).extrude(t).translate((x,y,z))
def posts(p,pts,d,z,end,bore,low,high):
 for x,y in pts:
  p=p.union(cyl(d,z,end-z,x,y)).cut(cyl(bore,low,high-low,x,y))
 return p
def cavity(z,t):return rect(W-2*wall,H-2*wall,R-wall,z,t)
a=rect(W,H,R,seam,D-seam).edges('>Z').fillet(1.45).edges('<Z').chamfer(.22)
a=a.cut(cavity(seam-1,inner-seam+1))
a=posts(a,bolts,5.4,seam,inner,pilot,seam-1,seam+6.6)
a=posts(a,lcd,4.35,20.6,inner,pilot,19.5,24.8)
a=posts(a,carrier,5.0,18.5,inner,pilot,17,23.5)
a=a.cut(rect(27.4,27.4,1,23,5,0,screen_y))
for x,y in keys:
 a=a.cut(cyl(8,23,5,x,y)).cut(c.Workplane('XY').circle(4).workplane(offset=.4).circle(4.4).loft().translate((x,y,D-.4)))
b=rect(W,H,R,0,seam).edges('<Z').fillet(1.45).edges('>Z').chamfer(.22).cut(cavity(wall,seam))
b=posts(b,bolts,5.4,wall,seam,2.4,-1,seam+1)
for x,y in bolts:b=b.cut(cyl(4.4,-1,3,x,y))
# Cable notch opens at the parting line to avoid a printed bridge.
b=b.cut(rect(14,5,0,3.8,10,0,-39))
# Side guides and supports leave a central tunnel for battery leads.
for side in [-1,1]:
 b=b.union(rect(1.6,17,.4,wall,2.9,side*6,-27.5))
 b=b.union(rect(1.6,17,.4,wall,4.6,side*10,-27.5))
 b=b.union(rect(5,1.6,.4,wall,4.6,side*6,-15.9))
# Piezo sound port in the back. Glue the plastic rim, keeping the aperture free.
b=b.cut(cyl(4.6,-1,5,18.6,-22.5))
guard_mount=list(itertools.product([-18.3,18.3],[-5,22]))
b=posts(b,guard_mount,5.2,wall,10.3,pilot,4.8,11)
guard=rect(41.8,36,2,10.3,1.6,0,8.5)
for x,y in guard_mount:guard=guard.cut(cyl(2.4,9,4,x,y))
cap=cyl(9.8,23,1.2).union(cyl(7.4,24.2,3.4).edges('>Z').fillet(.65))
bezel=rect(38,38,4,26,1,0,screen_y).edges('>Z').fillet(.4).cut(rect(26.4,26.4,.85,25,3,0,screen_y))
# Pre-wire B3F switches, feed leads through slots, retain with two small side fillets.
bridge=rect(47.6,12,1.6,16.5,2,0,key_y)
for x,y in carrier:bridge=bridge.cut(cyl(2.4,15,5,x,y))
for x,y in keys:
 for side in (-1,1):
  bridge=bridge.cut(rect(2.2,6.8,.4,15,5,x+3.25*side,y))
  bridge=bridge.union(rect(6,.9,.2,18.5,1.4,x,y+3.75*side))
parts={}; assembly=c.Assembly(name='NeonCat_B02')
def part(name,p,color,layer):
 assert p.val().isValid() and len(p.solids().vals())==1,name
 parts[name]=(p,color,layer)
 assembly.add(p,name=name,color=c.Color(*[int(color[i:i+2],16)/255 for i in [0,2,4]]))
def export(name,p,flip=False):
 if flip:p=p.rotate((0,0,0),(1,0,0),180)
 box=p.val().BoundingBox()
 p=p.translate((-(box.xmin+box.xmax)/2,-(box.ymin+box.ymax)/2,-box.zmin))
 p.val().exportStl(str(out/'print'/(name+'.stl')),tolerance=.015,angularTolerance=.08,relative=False)
lime='82ff13'
part('Front',a,lime,4);part('Rear',b,lime,0);part('Bezel',bezel,'232a30',5)
export('01_Front',a,True);export('02_Rear',b);export('03_Bezel',bezel);export('04_Cap_print_three',cap)
export('05_Switch_bridge',bridge);export('06_Cell_guard',guard)
for i,(x,y) in enumerate(keys):
 part('Key_'+chr(65+i),cap.translate((x,y,0)),'ffae1c' if i==1 else '273036',3)
 part('Switch_'+chr(65+i)+'_REF',rect(6,6,.2,18.5,3.5,x,y).union(cyl(3.5,22,.8,x,y)),'505b60',2)
part('Switch_bridge',bridge,'576672',2)
part('Cell_guard',guard,'455054',1.55)
# Simplified component envelopes only, not fabrication models.
board=rect(31,45,1.5,19,1.6,0,module_y)
for x,y in lcd:board=board.cut(cyl(3,18,4,x,y))
part('LCD_PCB_REF',board,'315778',2)
part('LCD_glass_REF',rect(26.6,29.6,.4,20.6,2.55,0,12.45),'191b20',2)
part('LCD_active_REF',rect(23.4,23.4,0,23.15,.05,0,screen_y),'ffeccc',2)
part('LCD_socket_REF',rect(20,6,.25,12.5,6.5,0,29),'eeeeea',2)
part('XIAO_REF',rect(17.8,21,1.91,4.7,1.2,0,-27.5),'204544',1)
part('XIAO_shield_REF',rect(13,11,.5,5.9,2.5,0,-23.5),'acb1b1',1)
part('USB_C_REF',rect(9,7,0,5.9,3.3,0,-36).edges('|Y').fillet(1.2),'a3a5a3',1)
part('Cell_REF',rect(29,36,2,2.8,4.75,0,8.5).edges('>Z or <Z').fillet(.9),'e0ae62',1)
part('Piezo_REF',cyl(12.6,1.8,6.9,18.6,-22.5),'202833',1)
# Use solid intersections, not bounding boxes, to check nominal placement.
log=[]
for (n,(p,_,_)),(m,(q,_,_)) in itertools.combinations(parts.items(),2):
 u,v=p.val().BoundingBox(),q.val().BoundingBox()
 if any(getattr(u,i+'max')<=getattr(v,i+'min')+1e-6 or getattr(v,i+'max')<=getattr(u,i+'min')+1e-6 for i in 'xyz'):continue
 vol=sum(t.Volume() for t in p.val().intersect(q.val()).Solids())
 if vol>.0001:log.append((n,m,vol))
print('Nominal solid overlaps in mm^3',log,flush=True)
assert not log
assembly.export(str(out/'model'/'NeonCat_B02.step'))
if os.getenv('NEON_VIEW'):
 view=out.parent/'v2'/'render';view.mkdir(exist_ok=True)
 for name,(p,col,layer) in parts.items():
  p.val().exportStl(str(view/(name+'.stl')),tolerance=.025,angularTolerance=.12,relative=False)
 (view/'parts.json').write_text(json.dumps({n:[col,layer] for n,(p,col,layer) in parts.items()}))
