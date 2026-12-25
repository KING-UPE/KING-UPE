"""The Blue Signal tower as ASCII STL, small enough to live inside the README."""
import math
T=[]
sub=lambda a,b:tuple(p-q for p,q in zip(a,b)); add=lambda a,b:tuple(p+q for p,q in zip(a,b)); mul=lambda a,k:tuple(p*k for p in a)
cross=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(a): m=math.sqrt(sum(p*p for p in a)); return mul(a,1/m)
def quad(a,b,c,d): T.extend([(a,b,c),(a,c,d)])
def beam(a,b,r):
    d=unit(sub(b,a)); u=unit(cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0))); v=cross(d,u)
    o=[add(mul(u,r*x),mul(v,r*y)) for x,y in ((1,1),(-1,1),(-1,-1),(1,-1))]
    for i in range(4): j=(i+1)%4; quad(add(a,o[i]),add(a,o[j]),add(b,o[j]),add(b,o[i]))
    quad(*(add(a,o[i]) for i in (3,2,1,0))); quad(*(add(b,o[i]) for i in range(4)))
def box(cx,cy,w,h,z0,z1): beam((cx,cy,z0),(cx,cy,z1),1) if False else slab(cx-w/2,cx+w/2,cy-h/2,cy+h/2,z0,z1)
def slab(x0,x1,y0,y1,z0,z1):
    p=lambda i,j,k:((x0,x1)[i],(y0,y1)[j],(z0,z1)[k])
    quad(p(0,0,0),p(1,0,0),p(1,0,1),p(0,0,1)); quad(p(1,1,0),p(0,1,0),p(0,1,1),p(1,1,1)); quad(p(0,1,0),p(0,0,0),p(0,0,1),p(0,1,1))
    quad(p(1,0,0),p(1,1,0),p(1,1,1),p(1,0,1)); quad(p(0,0,1),p(1,0,1),p(1,1,1),p(0,1,1)); quad(p(0,1,0),p(1,1,0),p(1,0,0),p(0,0,0))
lv=[(12.4,0),(10.3,10.4),(8.4,20),(6.7,29),(5,37.4),(3.2,45)]
C=lambda w,z:[(w,w,z),(-w,w,z),(-w,-w,z),(w,-w,z)]
slab(-19,19,-19,19,-2.4,-.6)
for k in range(5):
    A,B=C(*lv[k]),C(*lv[k+1]); solid=k<2; r=.72 if solid else .3
    for i in range(4):
        j=(i+1)%4; beam(A[i],B[i],r); beam(A[i],A[j],r*.8); beam(A[i],B[j],r*.62)
        if solid: beam(A[j],B[i],r*.62)
w=lv[2][0]+1.2; slab(-w,w,-w,w,19.6,20.6); w=lv[1][0]+1.1; slab(-w,w,-w,w,10,10.8)
beam((0,0,20.6),(0,0,26),.45); slab(-1.1,1.1,-1.1,1.1,25.4,27.6)
A=C(*lv[5]); [beam(A[i],A[(i+1)%4],.3) for i in range(4)]; beam((0,0,45),(0,0,51),.3); [beam(A[i],(0,0,46.5),.3) for i in range(4)]
f=lambda v:("%.2f"%v).rstrip("0").rstrip(".") if abs(v)>=.005 else "0"
def stl():
    o=["solid tower"]
    for a,b,c in T:
        q=cross(sub(b,a),sub(c,a)); m=math.sqrt(sum(t*t for t in q)) or 1
        o+=["facet normal "+" ".join(f(t/m) for t in q),"outer loop"]+["vertex "+" ".join(f(t) for t in p) for p in (a,b,c)]+["endloop","endfacet"]
    return "\n".join(o+["endsolid tower"])
if __name__=="__main__": s=stl(); open("tower.stl","w").write(s); print(len(T),"triangles",len(s)//1024,"KB")
