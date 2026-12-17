from pathlib import Path
import trimesh
files=sorted((Path(__file__).resolve().parents[1]/'print').glob('*.stl'))
assert len(files)==6
for f in files:
    m=trimesh.load(f)
    assert m.is_volume and m.is_watertight and m.body_count==1 and abs(m.bounds[0][2])<0.001,f
    print(f.name,m.extents.round(2),round(m.volume/1000,2),'cm3')
