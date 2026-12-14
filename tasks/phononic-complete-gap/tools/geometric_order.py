"""Untrusted graph separator ordering; it changes no mathematical claim."""
from fractions import Fraction as F
import numpy as np


def nested_order(mesh):
    faces={};adj=[]
    for ids,mat,volume,grad in mesh.tets:
        local=[]
        for a in range(4):
            face=tuple(sorted(ids[i] for i in range(4) if i!=a))
            if face not in faces:faces[face]=len(faces);adj.append(set())
            local.append(faces[face])
        for i in local:adj[i].update(j for j in local if j!=i)
    knots=[sorted(set(v[d] for v in mesh.vertices)) for d in range(3)]
    indexes=[{x:i for i,x in enumerate(row)} for row in knots]
    centers=np.zeros((len(faces),3),dtype=np.int64)
    for face,i in faces.items():
        centers[i]=[sum(indexes[d][mesh.vertices[v][d]] for v in face) for d in range(3)]

    def local_degree(nodes):
        active=set(nodes);graph={i:adj[i]&active for i in active};result=[]
        while active:
            i=min(active,key=lambda x:(len(graph[x]),x));neighbors=graph.pop(i);active.remove(i);result.append(i)
            for j in neighbors:graph[j].discard(i);graph[j].update(neighbors-{j})
        return result

    def recurse(nodes):
        if len(nodes)<=48:return local_degree(nodes)
        data=centers[nodes];spans=np.ptp(data,axis=0)
        axes=np.argsort(-spans)
        selected=None
        for axis in axes:
            coordinate=data[:,axis];lo,hi=int(coordinate.min()),int(coordinate.max())
            possibilities=[3*i for i in range((lo//3)+1,(hi+2)//3) if lo<3*i<hi]
            if not possibilities:continue
            median=float(np.median(coordinate));plane=min(possibilities,key=lambda x:abs(x-median))
            left={i for i in nodes if centers[i,axis]<plane}
            right={i for i in nodes if centers[i,axis]>plane}
            separator=set(nodes)-left-right
            # This repair makes the separator valid even on a non-Cartesian
            # tetrahedral mesh. On the graded cube it needs no extra nodes.
            moved=set()
            for i in left:moved.update(adj[i]&right)
            right-=moved;separator|=moved
            if left and right and len(separator)<len(nodes)*.6:
                selected=(left,right,separator);break
        if selected is None:return local_degree(nodes) if len(nodes)<=300 else sorted(nodes)
        left,right,separator=selected
        # After child elimination the separator is dense in the worst case;
        # a deterministic spatial order is sufficient for this proposal.
        sep=sorted(separator,key=lambda i:tuple(centers[i])+(i,))
        return recurse(sorted(left))+recurse(sorted(right))+sep

    face_order=recurse(list(range(len(faces))))
    return [3*i+c for i in face_order for c in range(3)]


def main():
    import argparse,json
    from pathlib import Path
    from numerical import Mesh,Budget
    p=argparse.ArgumentParser();p.add_argument("directory",type=Path)
    args=p.parse_args()
    data=json.loads((args.directory/"structure.json").read_text())
    mesh=Mesh(data,Budget(300,10000000))
    cert=json.loads((args.directory/"certificate.json").read_text())
    cert["free_cr"]["order"]=nested_order(mesh)
    cert["free_cr"]["backend"]="backward";cert["free_cr"]["shift"]="1/100000"
    dest=args.directory.with_name(args.directory.name+"-nd");dest.mkdir(exist_ok=True)
    (dest/"structure.json").write_bytes((args.directory/"structure.json").read_bytes())
    (dest/"certificate.json").write_text(json.dumps(cert))
    print(json.dumps({"directory":str(dest),"dimension":len(cert["free_cr"]["order"])}))


if __name__=="__main__":main()
