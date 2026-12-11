# Dump world-space bounding boxes (feet) of each top-level object in a SketchUp COLLADA (.dae) export.
# Usage: python3 tools/skp_bboxes.py model.dae [out.json]   (needs: pip install pycollada numpy)
# Model origin -> plan origin used for the baseline: X = x - 114.1, Y = 321.3 - y (feet).
import collada, numpy as np, json, sys, re
from collada import scene
d = collada.Collada(sys.argv[1], ignore=[collada.common.DaeUnsupportedError, collada.common.DaeBrokenRefError])
root = d.scene.nodes[0] if len(d.scene.nodes)==1 else None
tops = d.scene.nodes
# find SketchUp root node
def find_named(n, out):
    nm = getattr(n,'xmlnode',None)
    if nm is not None: 
        name = nm.get('name')
        if name and not re.match(r'^(group|instance)_\d+$', name) and name!='SketchUp': out.append(name)
    for c in getattr(n,'children',[]):
        if isinstance(c, scene.NodeNode): find_named(c.node, out)
        elif isinstance(c, scene.Node): find_named(c, out)
def pts(n, M):
    out=[]
    M2 = M @ n.matrix
    for c in n.children:
        if isinstance(c, scene.GeometryNode):
            for p in c.geometry.primitives:
                try:
                    v = p.vertex
                    if v is None or len(v)==0: continue
                    v = np.c_[v, np.ones(len(v))] @ M2.T
                    out.append(v[:, :3])
                except Exception: pass
        elif isinstance(c, scene.NodeNode):
            out += pts(c.node, M2)
        elif isinstance(c, scene.Node):
            out += pts(c, M2)
    return out
res=[]
sk=[n for n in d.scene.nodes if n.xmlnode.get('name')=='SketchUp'][0]
M0 = sk.matrix
for i,c in enumerate(sk.children):
    if not isinstance(c, scene.Node) and not isinstance(c, scene.NodeNode): continue
    n = c.node if isinstance(c, scene.NodeNode) else c
    P = pts(n, M0)
    if not P: continue
    P = np.vstack(P)/12.0
    names=[]; find_named(n, names)
    if isinstance(c, scene.NodeNode):
        names = [c.node.xmlnode.get('name')] + names
    mn, mx = P.min(0), P.max(0)
    res.append(dict(i=i, id=n.xmlnode.get('id'), names=list(dict.fromkeys(names))[:4], min=mn.round(2).tolist(), max=mx.round(2).tolist(), npts=len(P)))
json.dump(res, open(sys.argv[2] if len(sys.argv)>2 else 'nodes.json','w'), indent=0)
print(len(res))
