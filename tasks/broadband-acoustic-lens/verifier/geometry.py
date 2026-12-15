"""Exact polygon/rectangle geometry and certified interior covers.
No floating geometry is used. Boundaries have measure zero in the objective.
"""
from fractions import Fraction as Q
from math import isqrt
import re,time

class Invalid(ValueError):pass
class Limit(RuntimeError):pass
class Work:
 def __init__(self,limit=500000):self.left=limit
 def tick(self):
  self.left-=1
  if self.left<0:raise Limit('exact geometry operation budget')

def q(x):
 if type(x) is int:return Q(x)
 if isinstance(x,str) and re.fullmatch(r'[+-]?(?:[0-9]+(?:/[0-9]+)?|[0-9]*\.[0-9]+)',x):
  try:return Q(x)
  except (ValueError,ZeroDivisionError):pass
 raise Invalid('coordinate must be an integer or decimal/fraction string')
def pt(p):
 if not isinstance(p,list) or len(p)!=2:raise Invalid('point length')
 return tuple(map(q,p))
def rect(r):
 if not isinstance(r,list) or len(r)!=4:raise Invalid('rectangle length')
 a,b,c,d=map(q,r)
 if not(a<b and c<d):raise Invalid('nonpositive rectangle')
 return a,b,c,d

def canonical_rects(rs,work):
 """Unique vertical-strip representation; also proves disjoint interiors."""
 events={}
 for i,(a,b,c,d) in enumerate(rs):
  events.setdefault(a,[]).append((1,i,c,d));events.setdefault(b,[]).append((-1,i,c,d))
 xs=sorted(events);active={};out=[]
 for k,x in enumerate(xs[:-1]):
  for sign,i,c,d in events[x]:
   if sign<0:active.pop(i)
  for sign,i,c,d in events[x]:
   if sign>0:active[i]=(c,d)
  ys=sorted(active.values());merged=[]
  for c,d in ys:
   work.tick()
   if merged and c<merged[-1][1]:raise Invalid('open rectangle interiors overlap')
   if merged and c==merged[-1][1]:merged[-1]=(merged[-1][0],d)
   else:merged.append((c,d))
  if merged:
   key=tuple(merged)
   if out and out[-1][1]==x and out[-1][2]==key:out[-1]=(out[-1][0],xs[k+1],key)
   else:out.append((x,xs[k+1],key))
 return tuple(out)

def cover_in_rects(cover,geometry,work):
 # Exact intersection area through common vertical strips.
 A=canonical_rects(cover,work);B=canonical_rects(geometry,work)
 i=j=0;total=Q(0)
 while i<len(A) and j<len(B):
  a,b,ys=A[i];c,d,zs=B[j];left=max(a,c);right=min(b,d)
  if left<right:
   p=t=0;height=Q(0)
   while p<len(ys) and t<len(zs):
    work.tick();lo=max(ys[p][0],zs[t][0]);hi=min(ys[p][1],zs[t][1]);height+=max(Q(0),hi-lo)
    if ys[p][1]<=zs[t][1]:p+=1
    else:t+=1
   total+=(right-left)*height
  if b<=d:i+=1
  else:j+=1
 if total!=sum((b-a)*(d-c) for a,b,c,d in cover):raise Invalid('cover extends outside opening')
 return A

def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def bbox(a,b,c,d):return max(min(a[0],b[0]),min(c[0],d[0]))<=min(max(a[0],b[0]),max(c[0],d[0])) and max(min(a[1],b[1]),min(c[1],d[1]))<=min(max(a[1],b[1]),max(c[1],d[1]))
def on(p,a,b):return cross(a,b,p)==0 and min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and min(a[1],b[1])<=p[1]<=max(a[1],b[1])
def intersect(a,b,c,d,work):
 if not bbox(a,b,c,d):return False
 work.tick();x1=cross(a,b,c);x2=cross(a,b,d);y1=cross(c,d,a);y2=cross(c,d,b)
 return (x1*x2<0 and y1*y2<0) or (x1==0 and on(c,a,b)) or (x2==0 and on(d,a,b)) or (y1==0 and on(a,c,d)) or (y2==0 and on(b,c,d))
def edges(poly):return list(zip(poly,poly[1:]+poly[:1]))
def inside(p,poly):
 flag=False
 for a,b in edges(poly):
  if on(p,a,b):return None
  if (a[1]>p[1])!=(b[1]>p[1]):
   xx=a[0]+(p[1]-a[1])*(b[0]-a[0])/(b[1]-a[1])
   if xx>p[0]:flag=not flag
 return flag

def polygon_geometry(contours,work):
 if not isinstance(contours,list) or not contours:raise Invalid('empty contour list')
 polys=[]
 for row in contours:
  if not isinstance(row,list):raise Invalid('contour')
  poly=list(map(pt,row));n=len(poly)
  if n<3 or len(set(poly))!=n:raise Invalid('contour vertices')
  area=abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in edges(poly)))/2
  if area==0:raise Invalid('zero polygon area')
  es=edges(poly)
  for i,(a,b) in enumerate(es):
   for j in range(i+1,n):
    if j==i+1 or (i==0 and j==n-1):continue
    if intersect(a,b,*es[j],work):raise Invalid('self intersecting contour')
  # Adjacent edges may not overlap beyond their common vertex.
  for i in range(n):
   a,b,c=poly[i-1],poly[i],poly[(i+1)%n]
   if cross(a,b,c)==0 and (on(c,a,b) or on(a,b,c)):raise Invalid('backtracking adjacent edges')
  polys.append(poly)
 for i in range(len(polys)):
  for j in range(i):
   for a,b in edges(polys[i]):
    for c,d in edges(polys[j]):
     if intersect(a,b,c,d,work):raise Invalid('contour boundaries intersect or touch')
 depths=[sum(inside(poly[0],other) is True for j,other in enumerate(polys) if i!=j) for i,poly in enumerate(polys)]
 areas=[abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in edges(poly)))/2 for poly in polys]
 B=sum(((-1)**depth)*a for depth,a in zip(depths,areas))
 if B<=0:raise Invalid('nonpositive alternating opening area')
 return polys,B

def segment_hits_open_rectangle(p0,p1,r,work):
 a,b,c,d=r
 if max(p0[0],p1[0])<=a or min(p0[0],p1[0])>=b or max(p0[1],p1[1])<=c or min(p0[1],p1[1])>=d:return False
 work.tick();lo=Q(0);hi=Q(1)
 for start,delta,lower,upper in ((p0[0],p1[0]-p0[0],a,b),(p0[1],p1[1]-p0[1],c,d)):
  if delta==0:
   if not lower<start<upper:return False
  else:
   t0=(lower-start)/delta;t1=(upper-start)/delta
   lo=max(lo,min(t0,t1));hi=min(hi,max(t0,t1))
 return lo<hi

def cover_polygons(cover,polys,work):
 canon=canonical_rects(cover,work)
 for r in cover:
  for poly in polys:
   for a,b in edges(poly):
    if segment_hits_open_rectangle(a,b,r,work):raise Invalid('cover crosses a contour or contains a hole boundary')
  a,b,c,d=r;mid=((a+b)/2,(c+d)/2);flags=[inside(mid,poly) for poly in polys]
  if any(x is None for x in flags) or sum(x is True for x in flags)%2!=1:raise Invalid('cover rectangle is not inside opening')
 return canon

def automatic_cover(polys,work,depth=8):
 if type(depth) is not int or not 0<=depth<=12:raise Invalid('automatic cover depth')
 xs=[x for poly in polys for x,y in poly];ys=[y for poly in polys for x,y in poly]
 stack=[((min(xs),max(xs),min(ys),max(ys)),0)];out=[]
 while stack:
  r,level=stack.pop();hit=False
  for poly in polys:
   for a,b in edges(poly):
    if segment_hits_open_rectangle(a,b,r,work):hit=True;break
   if hit:break
  a,b,c,d=r
  if not hit:
   flags=[inside(((a+b)/2,(c+d)/2),poly) for poly in polys]
   if not any(x is None for x in flags) and sum(x is True for x in flags)%2==1:out.append(r)
  elif level<depth:
   x=(a+b)/2;y=(c+d)/2
   stack.extend([((a,x,c,y),level+1),((x,b,c,y),level+1),((a,x,y,d),level+1),((x,b,y,d),level+1)])
  if len(out)+len(stack)>60000:raise Limit('automatic cover piece budget')
 return out

def read_cover(raw):
 if raw is None:return []
 if not isinstance(raw,dict):raise Invalid('cover object')
 if set(raw)=={'rectangles'}:return list(map(rect,raw['rectangles']))
 if set(raw)=={'grid'}:
  g=raw['grid']
  if not isinstance(g,dict) or set(g)!={'origin','side','cells'}:raise Invalid('grid cover keys')
  ox,oy=pt(g['origin']);h=q(g['side'])
  if h<=0:raise Invalid('grid side')
  out=[]
  for ij in g['cells']:
   if not isinstance(ij,list) or len(ij)!=2 or any(type(i) is not int for i in ij):raise Invalid('grid cell')
   i,j=ij;out.append((ox+i*h,ox+(i+1)*h,oy+j*h,oy+(j+1)*h))
  return out
 raise Invalid('cover must contain rectangles or grid')

def geometry(data,limit=500000):
 work=Work(limit)
 if not isinstance(data,dict) or data.get('version')!=2:raise Invalid('version2 object')
 rawcover=data.get('integration_cover')
 auto=rawcover is None or (isinstance(rawcover,dict) and set(rawcover)=={'auto_depth'})
 cover=[] if auto else read_cover(rawcover)
 if data.get('kind')=='rectangles':
  rs=list(map(rect,data.get('rectangles',[])))
  if not rs:raise Invalid('empty opening')
  canonical_rects(rs,work);B=sum((b-a)*(d-c) for a,b,c,d in rs)
  for a,b,c,d in rs:
   if any(x*x+y*y>B for x in(a,b) for y in(c,d)):raise Invalid('normalized support disk')
  if not cover:cover=rs.copy()
  cover_canon=cover_in_rects(cover,rs,work)
 elif data.get('kind')=='contours':
  polys,B=polygon_geometry(data.get('contours'),work)
  if any(x*x+y*y>B for poly in polys for x,y in poly):raise Invalid('normalized support disk')
  if auto:cover=automatic_cover(polys,work,8 if rawcover is None else rawcover['auto_depth'])
  cover_canon=cover_polygons(cover,polys,work)
 else:raise Invalid('kind must be rectangles or contours')
 areaC=sum((b-a)*(d-c) for a,b,c,d in cover)
 if areaC>B:raise Invalid('cover area')
 reflect_x=[(-b,-a,c,d) for a,b,c,d in cover];reflect_y=[(a,b,-d,-c) for a,b,c,d in cover]
 symx=canonical_rects(reflect_x,work)==cover_canon;symy=canonical_rects(reflect_y,work)==cover_canon
 return {'area':B,'cover':cover,'cover_area':areaC,'eta':1-areaC/B,'symmetry_x':symx,'symmetry_y':symy,'remaining_geometry_operations':work.left}

def split_cover(info,limit=Q(1,64),max_pieces=30000):
 """Quadrant clipping is used only after exact cover-symmetry validation."""
 B=info['area'];out=[];maxside2=Q(0)
 def count(length):
  ratio=length*length/(B*limit*limit);n=isqrt(ratio.numerator//ratio.denominator)
  if n*n<ratio:n+=1
  return max(1,n)
 for a,b,c,d in info['cover']:
  if info['symmetry_x']:a=max(Q(0),a)
  if info['symmetry_y']:c=max(Q(0),c)
  if not(a<b and c<d):continue
  nx=count(b-a);ny=count(d-c)
  if len(out)+nx*ny>max_pieces:raise Limit('spatial quadrature piece budget')
  dx=(b-a)/nx;dy=(d-c)/ny
  maxside2=max(maxside2,dx*dx/B,dy*dy/B)
  for i in range(nx):
   for j in range(ny):out.append((a+i*dx,a+(i+1)*dx,c+j*dy,c+(j+1)*dy))
 return out,maxside2
