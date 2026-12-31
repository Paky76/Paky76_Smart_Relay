"""Checks binary or ASCII OpenSCAD STL: triangle edge incidence, bounds, signed volume."""
from pathlib import Path
from collections import Counter
import re, math, struct
import numpy as np
root=Path(__file__).resolve().parents[1]
rows=[]
for p in sorted((root/'STL').glob('*.stl')):
    raw=p.read_bytes()
    if len(raw)>=84 and len(raw)==84+50*struct.unpack_from('<I',raw,80)[0]:
        xyz=np.array([struct.unpack_from('<12fH',raw,off)[i:i+3] for off in range(84,len(raw),50) for i in (3,6,9)])
    else:
        xyz=np.array([[float(x) for x in line.split()[1:]] for line in raw.decode().splitlines() if line.strip().startswith('vertex ')])
    tri=xyz.reshape(-1,3,3)
    # ASCII exporter rounds coordinates, identical vertices are written identically.
    edges=Counter()
    for a,b,c in tri:
        a,b,c=map(tuple,(a,b,c))
        for u,v in ((a,b),(b,c),(c,a)):edges[tuple(sorted((u,v)))]+=1
    bad=sum(k!=2 for k in edges.values())
    volume=np.einsum('ij,ij->i',tri[:,0],np.cross(tri[:,1],tri[:,2])).sum()/6
    dim=xyz.max(0)-xyz.min(0)
    zero=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)<1e-10
    assert not bad,(p,bad)
    assert not zero.any(),(p,zero.sum())
    assert volume>0,(p,volume)
    assert abs(xyz.min(0)[2])<.001,(p,xyz.min(0))
    log=(root/'docs'/(p.stem+'_export.log')).read_text()
    assert 'Simple:        yes' in log and re.search(r'Volumes:\s+2\b',log),(p,log)
    rows.append((p.name,*dim,len(tri),volume/1000,bad))
    print('%s: %.2f x %.2f x %.2f mm, %d faces, %.3f cm³, nonmanifold edges=%d'%rows[-1])
report='STL VALIDATION / OpenSCAD CGAL and mesh edge incidence\nAll models have one closed solid; no boundary or non-manifold edges.\nDimensions in mm; volume geometric, not slicer material.\n\n'
for r in rows:report+='%s | %.2f x %.2f x %.2f mm | %d triangles | %.3f cm³ | bad edges %d\n'%r
report+='\nDigital geometry validation only; mechanical fit, tolerances, printer, and thermal behavior not physically tested.\n'
(root/'docs'/'STL_validation.txt').write_text(report)
