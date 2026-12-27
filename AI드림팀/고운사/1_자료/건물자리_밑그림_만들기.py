import math,sys,random
random.seed(3)
from PIL import Image,ImageDraw
S=.17; WW,HH=1152,2048
P=lambda x,y:((x-1074)*S,(y-800)*S)   # X=upstream(far), Y=right
cam=(-150,4,118); tgt=(48,-6,0); F=1900
def sub(a,b):return tuple(p-q for p,q in zip(a,b))
def nrm(a):
 l=math.sqrt(sum(p*p for p in a));return tuple(p/l for p in a)
def dot(a,b):return sum(p*q for p,q in zip(a,b))
f=nrm(sub(tgt,cam)); r=nrm((-f[1],f[0],0)); u=(-(f[2]*r[1]),f[2]*r[0],f[0]*r[1]-f[1]*r[0]); u=u if u[2]>0 else tuple(-q for q in u)
def pr(p):
 d=sub(p,cam);z=dot(d,f);return (WW/2+F*dot(d,r)/z,HH/2-F*dot(d,u)/z,z)
def ter(X,Y):
 h=0
 if Y<-52: h+=(-52-Y)*.62
 if Y>46: h+=(Y-46)*.6
 if X>120: h+=(X-120)*.38
 return min(h,75)+max(0,X)*.05+(3.2 if -45<Y<-3 and X>-45 else 0)
Q=[]
def poly(ps,c,b=0):
 q=[pr(p) for p in ps]
 if min(a[2] for a in q)>5: Q.append((sum(a[2] for a in q)/len(q)-b,[(a[0],a[1]) for a in q],c))
g=6
for i in range(-22,60):
 for j in range(-28,29):
  X,Y=i*g,j*g;h=ter(X+3,Y+3);c=(70,105,55)
  px,py=(X+3)/S+1074,(Y+3)/S+800
  if h-max(0,X)*.05<5:
   c=(120,150,85)
   if (840<px<1290 and 600<py<790) or (1270<px<1440 and 715<py<850) or (1340<px<1610 and 1060<py<1120) or (1600<px<1720 and 640<py<730): c=(205,190,155)
  poly([(a,b,ter(a,b)) for a,b in((X,Y),(X+g,Y),(X+g,Y+g),(X,Y+g))],c,-9)
def strip(pts,w,c):
 pts=[P(*p) for p in pts]
 for (a,b),(d,e) in zip(pts,pts[1:]):
  n=max(1,int(math.hypot(d-a,e-b)/4));l=math.hypot(d-a,e-b);nx,ny=-(e-b)/l*w,(d-a)/l*w
  for k in range(n):
   s,t=k/n,(k+1)/n;x1,y1,x2,y2=a+(d-a)*s,b+(e-b)*s,a+(d-a)*t,b+(e-b)*t
   poly([(x,y,ter(x,y)+.2) for x,y in((x1+nx,y1+ny),(x2+nx,y2+ny),(x2-nx,y2-ny),(x1-nx,y1-ny))],c,3)
strip([(250,905),(430,892),(580,850),(700,812),(780,793),(880,800),(1000,845),(1100,842)],1.6,(70,140,210))
strip([(250,1030),(500,970),(780,945),(1000,905),(1090,893),(1230,835),(1330,850),(1398,900),(1360,985),(1250,1015)],2,(228,214,180))
strip([(1310,615),(1420,560),(1540,540),(1700,460),(1840,385)],1.6,(228,214,180))
def bld(x,y,w,d,h,col,lift=0,rot=0,k=1):
 X,Y=P(x,y);a=w*S/2*k;b=d*S/2*k;z=ter(X,Y);t=math.radians(rot)
 R=lambda p,q,zz:(X+p*math.cos(t)-q*math.sin(t),Y+p*math.sin(t)+q*math.cos(t),zz)
 z0=z+lift;z1=z0+h
 C=[(-a,-b),(a,-b),(a,b),(-a,b)]
 for i in range(4):
  p,q=C[i],C[(i+1)%4];poly([R(*p,z0),R(*q,z0),R(*q,z1),R(*p,z1)],(170,70,50) if i%2 else (190,90,66),2)
 e=1.5;A,B=a+e,b+e;m=min(a,b);rh=z1+m*.85+.8
 if a>=b: r1,r2=(-(A-m*.7),0),(A-m*.7,0)
 else: r1,r2=(0,-(B-m*.7)),(0,B-m*.7)
 E=[(-A,-B),(A,-B),(A,B),(-A,B)];n=lambda *v:[R(p[0],p[1],zz) for p,zz in v]
 dk=tuple(int(q*.72) for q in col)
 if a>=b: fs=[(E[0],E[1],r2,r1),(E[2],E[3],r1,r2),(E[1],E[2],r2),(E[3],E[0],r1)]
 else: fs=[(E[1],E[2],r2,r1),(E[3],E[0],r1,r2),(E[0],E[1],r1),(E[2],E[3],r2)]
 for i,v in enumerate(fs): poly(n(*[(p,rh if p in(r1,r2) else z1) for p in v]),dk if i%2 else col,4)
G=(95,100,110)
bld(512,971,10,30,4.5,G);bld(789,937,28,52,4,G,rot=-8);bld(856,897,26,22,3,G)
bld(1074,843,45,88,3.6,(40,90,170),lift=2.5)
for q in [(1145,753,78,26,4),(1164,648,48,38,4.5),(1215,697,26,50,3),(1096,682,50,76,3.2),(1030,719,80,22,3),(1021,657,50,25,3),(966,690,24,56,3),(907,690,40,26,3),(853,664,38,22,3),(1254,631,50,25,3),(1415,513,38,22,3),(1577,458,48,20,3),(1685,418,44,28,4),(1301,790,22,34,4),(1383,1094,48,34,3.5),(1470,1094,48,34,3.5),(1563,1085,48,34,3.5),(1697,676,14,34,3),(1664,611,12,12,2.5),(1646,517,24,16,2.5)]: bld(*q,G)
bld(1633,707,62,28,3,G,rot=10)
bld(1385,785,46,74,7,(200,150,40))
bld(1347,544,32,34,3.6,(150,60,160));bld(1350,603,26,10,3,(150,60,160))
for a,b in[((1310,512),(1385,512)),((1385,512),(1385,605)),((1310,512),(1310,605)),((1310,605),(1335,605)),((1365,605),(1385,605))]:
 p,q=P(*a),P(*b);poly([(*p,ter(*p)),(*q,ter(*q)),(*q,ter(*q)+2),(*p,ter(*p)+2)],(215,200,170),2)
bld(1295,996,5,5,4,(235,235,235))
for a,b in [((845,690),(960,752)),((960,752),(1070,760)),((1070,760),(1100,768)),((1190,768),(1225,765)),((1225,765),(1228,825))]:
 p,q=P(*a),P(*b);poly([(*p,ter(*p)-3.2),(*q,ter(*q)-3.2),(*q,ter(*q)+.3),(*p,ter(*p)+.3)],(150,145,135),1)
for _ in range(5200):
 X=random.uniform(-60,330);Y=random.uniform(-150,150)
 if ter(X,Y)-max(0,X)*.05<5.5+random.random()*2: continue
 z=ter(X,Y);R=random.uniform(2,3.6);t=random.randint(-14,14);x,y,d=pr((X,Y,z+5))
 if d>5: Q.append((d-2,(x,y,F*R/d),(52+t,96+t,44+t)))
im=Image.new('RGB',(WW,HH),(205,225,240));d=ImageDraw.Draw(im)
for z,p,c in sorted(Q,key=lambda t:-t[0]): (d.ellipse((p[0]-p[2],p[1]-p[2]*1.2,p[0]+p[2],p[1]+p[2]*1.2),fill=c) if isinstance(p,tuple) else d.polygon(p,fill=c))
im.save(sys.argv[1])
