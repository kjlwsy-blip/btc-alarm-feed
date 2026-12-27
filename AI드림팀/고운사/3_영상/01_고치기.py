import sys;from 날씨_도구 import *
R=sys.argv[1];F=load(R+'/3_영상/받은원본/01_플로우원본.mp4')
I1,I2=still(R+'/2_이미지/1_빈골짜기.png'),still(R+'/2_이미지/2_681년_창건.png')
yy=np.arange(H,dtype=np.float32)[:,None,None];ref=np.s_[760:1000,20:170]
mu,sd=I2[ref].mean((0,1)),I2[ref].std((0,1))
def src(s,norm=True):
 i=int(s);a=s-i;x=f(F[i]) if a<.05 else f(F[i])*(1-a)+f(F[min(i+1,191)])*a
 if norm:
  m,d=x[ref].mean((0,1)),x[ref].std((0,1));x=np.clip((x-m)*np.clip(sd/d,.7,1.8)+mu,0,1)
 return x
top=1-ss(540,600,yy)
yard=poly([[(172,598),(395,598),(398,700),(378,772),(290,800),(262,790),(236,745),(172,728)]],7)
mid=poly([[(253,604),(404,604),(404,687),(253,687)]],5)
hp=[(213,641),(256,675),(252,690),(245,694),(245,722),(183,722),(183,700),(174,694)]
rp=[(224,598),(252,612),(249,634),(243,650),(190,650),(186,630),(203,604)]
Mh,Mr=poly([hp],1),poly([rp],1);Bh,Br=poly([hp],5),poly([rp],5)
bg=np.roll(I2,-82,1)
def rear(x):
 c=np.concatenate([x,Mh],2)[636:726,170:260];n=69
 r=[np.asarray(Image.fromarray(c[...,i]).resize((n,n),1)) for i in range(4)]
 o=np.zeros((H,W,4),np.float32);o[596:596+n,191:191+n]=np.stack(r,2);return o[...,:3],o[...,3:]
wipe=lambda a,b,lo,hi,k:np.clip((yy-(lo+(hi-lo)*ss(a,b,k)))/3,0,1)
wx=Wx(31,fog=[(-1,0,.7,2.2,1.5),(5.9,6.3,6.6,7.3,.5)],night=(3.9,4.6,5.2,6),birds=2.5)
def fn(k):
 w0=src(180+min(11,k*.25),False)*(1-top)+I1*top
 e=ss(24,46,k)
 if e>0:
  s2=float(np.interp(k,[24,84,100,128,150,192],[60,66,76,97,111,113]));s1=float(np.interp(k,[24,150,192],[54,95,97]))
  y=src(s2);z=src(s1);z=z*(1-yard)+y*yard;z=z*(1-top)+I2*top;z=z*(1-mid)+I2*mid
  z=z*(1-np.maximum(Bh,Br))+bg*np.maximum(Bh,Br)
  if k<136:
   c,m=rear(src(66) if k<74 else src(66)*(1-ss(74,82,k))+src(80)*ss(74,82,k));m=m*wipe(40,68,652,594,k);z=z*(1-m)+c*m
  m=Mr*ss(116,134,k);z=z*(1-m)+I2*m
  m=Mh*wipe(48,84,724,638,k);q=src(max(66,s2));z=z*(1-m)+q*m
  t=ss(150,172,k)
  if t>0:
   g=src(min(6,max(0,k-150)*.15),False);g=g*(1-yard)+I2*yard;g=g*(1-top)+I2*top;z=z*(1-t)+g*t
  x=w0*(1-e)+z*e
 else:x=w0
 return wx(x,k/24)
render(fn,192,R+'/3_영상/01_고친것.mp4','fx1.jpg')
