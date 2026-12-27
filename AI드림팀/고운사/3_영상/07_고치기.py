import sys;from 날씨_도구 import *
R=sys.argv[1];F=load(R+'/3_영상/받은원본/07_플로우원본.mp4')
A,B=still(R+'/2_이미지/7_1904년.png'),still(R+'/2_이미지/8_산불전_고운사.png')
yy=np.arange(H,dtype=np.float32)[:,None,None]
rc=lambda a,b,c,d,e:poly([[(a,b),(c,b),(c,d),(a,d)]],e)
cy=poly([[(150,568),(352,568),(364,650),(364,742),(334,850),(266,1004),(26,1004)]],5)
keep=np.maximum.reduce([cy*0,rc(88,518,240,640,6),rc(74,414,368,524,6),rc(460,908,527,988,4),1-ss(380,440,yy)*np.ones((H,W,1),np.float32)])
yard=poly([[(150,632),(290,632),(340,640),(362,700),(364,742),(334,850),(266,1004),(26,1004),(120,700)]],5)
right=rc(572,462,692,614,7);ph=rc(436,530,562,612,6);ctr=poly([[(292,500),(440,500),(440,600),(420,650),(270,650),(262,610),(292,600)]],7)
road=np.maximum(rc(476,790,590,992,6),rc(402,560,500,724,6))
def src(s):
 i=int(s);a=s-i;return f(F[i]) if a<.05 else f(F[i])*(1-a)+f(F[i+1])*a
wx=Wx(53,snow=(.2,.9,1.9,3),night=(4.8,5.3,5.8,6.4),rain=(6.1,6.4,6.7,7.2),fog=[(6,6.4,6.8,7.5,.4)],birds=2.9)
def fn(k):
 x=src(177+min(13,k*.3));e=ss(22,46,k)
 if e>0:
  z=src(float(np.interp(k,[22,60,84,150,192],[20,40,60,88,88])));z=z*(1-ph)+B*ph
  r=src(float(np.interp(k,[22,150,192],[44,98,98])));w=np.clip((yy-(616-160*ss(40,92,k)))/4,0,1);r=A*(1-w)+r*w
  z=z*(1-right)+r*right;x=x*(1-e)+z*e
  t=ss(122,146,k)
  if t>0:
   g=src(min(6,max(0,k-122)*.09));m=np.maximum.reduce([ctr,ph,right,road]);g=g*(1-m)+B*m;x=x*(1-t)+g*t
 x=x*(1-keep)+B*keep;x=x*(1-yard)+B*yard
 return wx(x,k/24)
if __name__=='__main__':render(fn,192,R+'/3_영상/07_고친것.mp4','fx7.jpg')
