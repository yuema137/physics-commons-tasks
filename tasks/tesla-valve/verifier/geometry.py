"""Exact rational polygon admission and triangulation for the continuum task."""
from fractions import Fraction as F
import hashlib
import json
import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
from pathlib import Path

MAX_DESIGN_BYTES=8*1024*1024

def rational(x):
    if type(x) is int:return F(x)
    if type(x) is not str:raise ValueError('coordinates and physical parameters must be integers or rational strings')
    try:return F(x)
    except (ValueError,ZeroDivisionError) as e:raise ValueError('invalid rational number') from e

def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def area2(points):return sum((a[0]*b[1]-a[1]*b[0] for a,b in zip(points,points[1:]+points[:1])),F(0))
def on_segment(a,b,p):return cross(a,b,p)==0 and min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and min(a[1],b[1])<=p[1]<=max(a[1],b[1])

def intersects(a,b,c,d):
    if max(a[0],b[0])<min(c[0],d[0]) or max(c[0],d[0])<min(a[0],b[0]) or max(a[1],b[1])<min(c[1],d[1]) or max(c[1],d[1])<min(a[1],b[1]):return False
    ab_c=cross(a,b,c);ab_d=cross(a,b,d);cd_a=cross(c,d,a);cd_b=cross(c,d,b)
    if ab_c*ab_d<0 and cd_a*cd_b<0:return True
    return (ab_c==0 and on_segment(a,b,c)) or (ab_d==0 and on_segment(a,b,d)) or (cd_a==0 and on_segment(c,d,a)) or (cd_b==0 and on_segment(c,d,b))

def normalize_polygon(raw):
    if not isinstance(raw,list):raise ValueError('each obstacle must be a polygon vertex list')
    points=[]
    for xy in raw:
        if not isinstance(xy,list) or len(xy)!=2:raise ValueError('each vertex needs two coordinates')
        x,y=map(rational,xy)
        if not (0<=x<=4 and 0<=y<=2):raise ValueError('obstacle vertices must lie in [0,4] x [0,2]')
        if not points or points[-1]!=(x,y):points.append((x,y))
    if len(points)>1 and points[-1]==points[0]:points.pop()
    if len(points)<3:raise ValueError('an obstacle needs at least three distinct vertices')
    changed=True
    while changed and len(points)>=3:
        changed=False
        for i,b in enumerate(points):
            a=points[i-1];c=points[(i+1)%len(points)]
            if cross(a,b,c)==0:
                if not on_segment(a,c,b):raise ValueError('polygon boundary backtracks')
                points.pop(i);changed=True;break
    if len(points)<3 or area2(points)==0:raise ValueError('zero-area obstacle')
    n=len(points)
    for i in range(n):
        for j in range(i+1,n):
            if j==i+1 or (i==0 and j==n-1):continue
            if intersects(points[i],points[(i+1)%n],points[j],points[(j+1)%n]):raise ValueError('polygon boundary self-intersects or self-touches')
    if area2(points)<0:points.reverse()
    first=min(range(len(points)),key=lambda i:points[i])
    return points[first:]+points[:first]

def in_triangle(t,p):return all(cross(t[i],t[(i+1)%3],p)>=0 for i in range(3))

def triangulate(points):
    """Ear clipping on a simple CCW polygon, with exact predicates."""
    remaining=list(points);triangles=[]
    while len(remaining)>3:
        for i,b in enumerate(remaining):
            a=remaining[i-1];c=remaining[(i+1)%len(remaining)]
            if cross(a,b,c)<=0:continue
            t=(a,b,c)
            if any(in_triangle(t,p) for j,p in enumerate(remaining) if j not in ((i-1)%len(remaining),i,(i+1)%len(remaining))):continue
            triangles.append(t);remaining.pop(i);break
        else:raise RuntimeError('exact triangulation did not finish')
    if cross(*remaining)<=0:raise RuntimeError('degenerate final triangle')
    triangles.append(tuple(remaining))
    if sum((cross(*t) for t in triangles),F(0))!=area2(points):raise RuntimeError('triangulation area identity failed')
    return triangles

def load_design(submission):
    path=Path(submission)/'design.json'
    if not path.is_file() or path.is_symlink():raise ValueError('design.json must be a regular file')
    if path.stat().st_size>MAX_DESIGN_BYTES:raise ValueError('design.json exceeds the 8 MiB input budget')
    def pairs(items):
        d={}
        for key,value in items:
            if key in d:raise ValueError('duplicate JSON key')
            d[key]=value
        return d
    data=json.loads(path.read_text(),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON number')))
    if not isinstance(data,dict) or set(data)!={'schema','obstacles','reynolds','bounds'} or type(data['schema']) is not int or data['schema']!=2:raise ValueError('expected schema=2, obstacles, reynolds and bounds')
    if not isinstance(data['obstacles'],list):raise ValueError('obstacles must be a polygon list')
    re=rational(data['reynolds'])
    if re<=0:raise ValueError('Reynolds number must be positive')
    if not isinstance(data['bounds'],dict) or set(data['bounds'])!={'forward','reverse'}:raise ValueError('bounds needs forward and reverse')
    bounds={}
    for direction in ('forward','reverse'):
        raw=data['bounds'][direction]
        if not isinstance(raw,list) or len(raw)!=2:raise ValueError('each pressure enclosure needs lower and upper bounds')
        lo,hi=map(rational,raw)
        if not 0<lo<=hi:raise ValueError('pressure bounds must be positive and ordered')
        bounds[direction]=(lo,hi)
    if bounds['forward'][1]>80:raise ValueError('forward pressure upper bound exceeds 80')
    polygons=[normalize_polygon(p) for p in data['obstacles']]
    triangles=[t for p in polygons for t in triangulate(p)]
    canonical={'reynolds':str(re),'triangles':[[[str(x),str(y)] for x,y in t] for t in triangles],'bounds':{k:[str(v) for v in values] for k,values in bounds.items()}}
    digest=hashlib.sha256(json.dumps(canonical,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    return {'polygons':polygons,'triangles':triangles,'reynolds':re,'bounds':bounds,'instance_sha256':digest}

if __name__=='__main__':
    import sys,signal
    def resource_timeout(signum,frame):raise TimeoutError('geometry processing exceeded its 300 second compute budget')
    signal.signal(signal.SIGALRM,resource_timeout);signal.alarm(300)
    try:
        if len(sys.argv)!=2:raise ValueError('usage: geometry.py SUBMISSION_DIRECTORY')
        design=load_design(sys.argv[1])
        result={'geometry_valid':True,'scope':'geometry_only','obstacle_count':len(design['polygons']),
                'triangle_count':len(design['triangles']),'reynolds':str(design['reynolds']),
                'instance_sha256':design['instance_sha256']}
    except (ValueError,OSError,RuntimeError,ArithmeticError) as exc:
        result={'geometry_valid':False,'scope':'geometry_only','reason':str(exc)}
    print(json.dumps(result,sort_keys=True))
    raise SystemExit(0 if result['geometry_valid'] else 1)
