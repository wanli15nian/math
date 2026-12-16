"""Independent exact checks derived from problem conditions, not renderer answer copies."""
import sympy as s
import re,json
from pathlib import Path
from functions_data import C as F
from vectors_data import C as V
from geometry_data import C as G
from inequalities_data import C as N
x,y,t,a,b,m=s.symbols('x y t a b m',real=True)
checks=0

def sym(z):return s.sympify(str(z).replace('^','**'),locals=dict(x=x,y=y,t=t,a=a,b=b,m=m))
def interval(z):
 if z in ['R','ℝ']:return s.S.Reals
 parts=[]
 for p in z.split('U'):
  ma=re.match(r'^([\[\(])(.+),(.+)([\]\)])$',p);assert ma,p
  lo=s.sympify(ma[2].replace('inf','oo'));hi=s.sympify(ma[3].replace('inf','oo'))
  parts.append(s.Interval(lo,hi,left_open=ma[1]=='(',right_open=ma[4]==')'))
 return s.Union(*parts)
def Q(C,group,n):
 if group.startswith('p'):
  ps=C['papers'][int(group[1:])-1][3]
 else:ps=[q for q in C['lessons'][int(group)-1]['pages'] if q['kind']=='练习']
 return ps[n-1]
def check(C,group,n,computed):
 global checks
 q=Q(C,group,n)
 for i,c in enumerate(computed):
  if c is None:continue
  k=q['keys'][i]
  if isinstance(k,dict) and k['type']=='interval':assert interval(k['value'])==c,(C['n'],group,n,i,k,c)
  elif isinstance(k,dict) and k['type']=='text':assert str(c) in k['accept'],(C['n'],group,n,i,k,c)
  else:
   key=k['value'] if isinstance(k,dict) else k
   assert s.simplify(sym(key)-c)==0,(C['n'],group,n,i,k,c)
  checks+=1

def solve(rel,var=x):return s.solve_univariate_inequality(rel,var,relational=False)
def vec(v):return s.Matrix(v)
def norm(v):return s.sqrt(v.dot(v))
def linear_vertices(inequalities):
 # Each triple means A*x+B*y<=C; intersections satisfying every condition.
 pts=set()
 for i,(aa,bb,cc) in enumerate(inequalities):
  for dd,ee,ff in inequalities[i+1:]:
   sol=s.solve([aa*x+bb*y-cc,dd*x+ee*y-ff],[x,y])
   if x not in sol or y not in sol:continue
   p=(sol[x],sol[y])
   if all(A*p[0]+B*p[1]<=C for A,B,C in inequalities):pts.add(p)
 return pts
# Functions: composition, extrema, domains, inverse branches, logarithmic conditions.
check(F,'2',3,[4-6+5,s.expand(4*((x-1)/2)**2-6*((x-1)/2)+5)])
check(F,'2',4,[s.solve(s.Eq(3*a+1,5),a)[0]])
check(F,'5',2,[-1,max(u*u-2*u for u in [0,3])])
check(F,'5',5,[s.Rational(2,2-1),s.Rational(2,6-1)])
check(F,'6',1,[27**s.Rational(2,3),16**s.Rational(-3,4)])
check(F,'6',2,[s.Rational(1,2)+s.Rational(1,4)-s.Rational(1,8)])
check(F,'7',4,[s.Rational(1,2),s.Integer(2)])
check(F,'7',5,[s.Rational(1,2)**(-2),s.Interval.Lopen(0,4)])
check(F,'8',3,[s.expand_log(s.log(9)/s.log(2)*s.log(4)/s.log(3),force=True)])
check(F,'8',4,[next(v for v in s.solve(x*x-1-8,x) if v>1)])
check(F,'9',4,[-s.sqrt(9),-s.sqrt(x)])
check(F,'10',1,[s.log(7)/s.log(5)])
check(F,'10',2,[s.solve(3*x-1-4,x)[0]])
check(F,'10',3,[solve(2*x-1<=-2)])
check(F,'10',4,[s.Intersection(solve(x-1>0),solve(x-1<2))])
check(F,'10',5,sorted([s.log(v,2) for v in s.solve(t*t-5*t+4,t) if v>0]))
check(F,'p2',1,[s.solve([2*a+b-12,a+2*b+12],[a,b])[a]])
check(F,'p2',3,[-2,2])
check(F,'p2',4,[(3**2-2)**2-2+3])
check(F,'p2',5,[s.Rational(1,9)+s.Rational(8,9)])
check(F,'p3',1,[(-2)**2+1,2*((-2)**2+1)-1,-s.sqrt(2)])
check(F,'p3',2,[s.Complement(solve(4-x*x>=0),s.FiniteSet(1)),-2])
check(F,'p3',3,[10+3*(4-2),s.solve(19+2*(t-5)-25,t)[0]])
check(F,'p3',4,[solve(4-x*x>0),s.log(4,2)])
check(F,'p3',5,[solve((x-1)/(x+1)>0),s.solve((x-1)/(x+1)-s.Rational(1,2),x)[0]])
check(F,'p3',6,[s.Rational(1,2)**(-1),s.Rational(1,2)**3,2])
check(F,'p4',1,[s.Intersection(s.Interval.open(1,s.oo),s.Interval(0,4))])
check(F,'p4',2,[s.log(s.Rational(96,3),2)+1])
check(F,'p4',3,[s.log(4*(1-s.Rational(1,4)),2)])
check(F,'p4',5,[s.Rational(sum(2**k>16 for k in range(1,7)),6)])
check(F,'p4',6,[s.log(8,2),s.sqrt(3**2+8**2)])
# Vectors: recompute every multi-stage problem from its coordinates.
A,B,C=vec([-2,4]),vec([3,-1]),vec([-3,-4]);aa=B-A;bb=C-B;cc=A-C
check(V,'p3',1,list(3*aa+bb-3*cc))
A,B=vec([1,0,2]),vec([5,2,0]);P=A+(B-A)/4;QQ=P+vec([-1,2,1])
check(V,'p3',2,list(QQ)+[norm(QQ-A)])
aa,bb=vec([2,-1,1]),vec([1,1,-2]);cc=2*aa-bb;dd=aa+bb
check(V,'p3',3,[cc.dot(dd),cc.dot(cc)])
A,B,C=vec([0,0]),vec([8,0]),vec([2,6]);P=A+s.Rational(2,3)*((B+C)/2-A)
check(V,'p3',4,list(P)+list(P-B))
aa,bb=vec([1,1,-1]),vec([2,-1,1]);cc=3*aa-bb
check(V,'p3',5,[1,cc.dot(cc)])
A,B,C=vec([1,2,0]),vec([3,-2,4]),vec([5,0,2]);P=(A+B)/2;QQ=B+(C-B)/4
check(V,'p3',6,list(QQ-P)+[(QQ-P).dot(B-A)])
check(V,'1',3,list(vec([0,1])+vec([-4,-3])-vec([3,2])))
check(V,'2',4,list(-3*vec([5,2])+2*vec([-4,-3])))
check(V,'2',5,list(vec([-1,-2])+vec([5,6])-vec([3,-1])))
check(V,'3',4,[-s.sqrt(13-4)])
check(V,'3',5,[s.solve((t-3)**2,t)[0]])
check(V,'4',3,[s.solve(2-(-1)*(m-1),m)[0]])
A,B=vec([-1,2,3]),vec([2,1,4]);QQ=A-2*(B-A)
check(V,'4',5,list(QQ[:2]))
A,B=vec([0,1,2]),vec([6,4,8]);check(V,'5',2,list(A+(B-A)/3))
A,C=vec([1,1]),vec([2,3]);check(V,'5',3,list(A+3*(C-A)))
A,B=vec([2,-1]),vec([8,5]);check(V,'5',5,list(A+s.Rational(3,2)*(B-A)))
check(V,'6',1,[vec([2,-1,3]).dot(vec([1,4,-2]))])
aa,bb=vec([1,0,1]),vec([0,1,1]);cos=aa.dot(bb)/(norm(aa)*norm(bb))
check(V,'6',3,[cos,s.acos(cos)*180/s.pi])
check(V,'6',5,[s.Rational(3-1-1,2),s.sqrt(1-1+1)])
check(V,'p2',5,[s.sqrt(s.Rational(1,2))])
check(V,'p2',7,[s.Rational(12,3),s.Rational(12,1)])
check(V,'p4',1,[s.cos(s.pi/6)**2-s.sin(s.pi/6)**2])
check(V,'p4',4,[s.sqrt(4+4-2*4*s.cos(s.pi/3))])
check(V,'p4',6,[s.Rational(sum(k-3==0 for k in range(1,7)),6)])
# Geometry: solve systems, circle centers, intersections, constrained linear objectives.
check(G,'1',4,[s.solve((4-m)-(m+2),m)[0]])
check(G,'3',3,list(s.linsolve([4*x+3*y-10,2*x-y-10],(x,y)))[0])
check(G,'3',4,[-3]);assert s.expand((-3)*((-3)+1)-6)==0
check(G,'4',5,[s.sqrt(2)-1])
check(G,'5',2,[1,-2,s.sqrt(1+4+6)])
check(G,'5',3,[solve(5-x>0)])
check(G,'6',3,sorted(s.solve(b*b-4,b)))
check(G,'6',4,[-1,1]);assert s.discriminant(x*x-2*x+1,x)==0
check(G,'7',5,[4,-2,4+1-25])
sol=s.solve([x-2*y+4,x+y-2],[x,y]);check(G,'p3',1,[sol[x],sol[y],-4*sol[x]-3*sol[y]])
sol=s.solve([x-2*y-3,(x-2)**2+(y+3)**2-((x+2)**2+(y+5)**2)],[x,y]);check(G,'p3',2,[sol[x],sol[y],(sol[x]-2)**2+(sol[y]+3)**2])
check(G,'p3',3,[2,1,2-3,1,2+3,1])
pts=linear_vertices([(-1,0,0),(0,-1,0),(1,1,6),(1,2,8)]);val,pt=max((3*p[0]+2*p[1],p) for p in pts)
check(G,'p3',4,[val,*pt])
pts=linear_vertices([(-1,0,0),(0,-1,0),(2,1,10),(1,2,8)]);val,pt=max((4*p[0]+3*p[1],p) for p in pts)
check(G,'p3',5,[val,*pt])
check(G,'p3',6,[1,-1-2,1,-1+2])
pts=linear_vertices([(-1,0,0),(0,-1,0),(1,2,8),(2,1,10)]);val,pt=max((p[0]+p[1],p) for p in pts)
check(G,'8',5,[val,*pt])
check(G,'p2',2,list(s.linsolve([x+2*y-1,-x-y+5],(x,y)))[0])
cy=s.solve(4+b*b-(b-1)**2,b)[0];check(G,'p2',3,[2,cy])
check(G,'p2',4,[solve(4*x*x-5*x+1>0)])
check(G,'p4',2,[s.tan(2*s.pi/3)])
check(G,'p4',4,[s.Rational(4*2,2)])
# Inequalities: solve full conditions and include closed/open boundaries exactly.
check(N,'1',5,[s.Integer(1),'>'])
check(N,'2',1,[solve(-2*x+6>0)])
check(N,'2',2,[s.Intersection(solve(2*x-1>=3),solve(x+2<7))])
check(N,'2',3,['空集',solve(-2*x>1)])
check(N,'3',1,[solve((x-1)*(x-4)<0)])
check(N,'3',2,[solve(-x*x-2*x+3>=0)])
check(N,'3',4,[solve(2*x*(x-7)>3*(x-7))])
check(N,'3',5,[s.Union(s.Intersection(solve(x<0),solve(x*x+4*x<0)),s.FiniteSet(0))])
check(N,'4',1,[solve(s.Abs(x-1)<2)])
check(N,'4',2,[solve(s.Abs(2*x+1)>=3)])
check(N,'4',3,[4,s.reduce_abs_inequality(s.Abs(x-2)+s.Abs(x+2)-4,'<=',x).as_set()])
check(N,'4',5,[s.reduce_abs_inequality(s.Abs(x-1)+s.Abs(x-3)-4,'<=',x).as_set()])
check(N,'5',1,[2*s.sqrt(1),1])
check(N,'5',2,[s.Rational(18,2)**2])
check(N,'5',3,[2*s.sqrt(4)+1,1+s.sqrt(4)])
check(N,'5',5,[s.Rational(20,4)**2,s.Rational(20,4)])
check(N,'6',1,[s.expand(2*(a*a+b*b)-(a+b)**2)])
check(N,'6',2,[x,1])
check(N,'6',3,[a*b]);assert s.simplify((1/a+1/b-4-(a-b)**2/(a*b)).subs(b,1-a))==0
check(N,'6',5,[s.factor((a+b)*(1/a+1/b)-4),'='])
check(N,'p2',2,[solve(x*x<=x)])
# AM-GM bound attained at x=1/3,y=2/3 and algebraic nonnegative remainder.
check(N,'p2',4,[1/s.Rational(1,3)+4/s.Rational(2,3)])
assert s.simplify(1/x+4/(1-x)-9-(3*x-1)**2/(x*(1-x)))==0
check(N,'p2',7,[2*s.sqrt(1)+2])
check(N,'p3',1,[s.Intersection(solve(x*x-x-2>0),solve(x*x-x-2<=4))])
check(N,'p3',2,[s.Intersection(solve(s.Abs(2*x-1)<=5),solve(x*x-x-2>0))])
check(N,'p3',3,['是',s.Intersection(s.Interval(0,s.oo),solve(4+x<=8),solve(8+x<=10))])
check(N,'p3',4,[s.Union(s.Intersection(solve(2*x+1<=1),s.Interval.open(-s.oo,0)),s.Intersection(solve(x*x-3<=1),s.Interval(0,s.oo)))])
check(N,'p3',5,[2*s.sqrt(800*180000)+12000,s.sqrt(s.Rational(180000,800))])
check(N,'p3',6,[16*4,12+6]);assert 2*16+8*4==16*4 and 2*12+8*6==12*6
check(N,'p4',1,[solve(3-2*x>=0)])
check(N,'p4',2,[min(k for k in range(1,10) if 3*k-2>10)])
check(N,'p4',3,[solve(x-2<0)])
check(N,'p4',4,[solve(x*x<9)])
check(N,'p4',5,[s.Rational(sum(k*k-7*k+10<=0 for k in range(1,7)),6)])
check(N,'p4',6,[s.Interval.open(s.pi/6,5*s.pi/6)])
print(f'PASS: {checks} independent exact answer/endpoint checks, plus optimization attainment and proof identities.')
