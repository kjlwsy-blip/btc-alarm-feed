import cv2,sys,subprocess,numpy as np
from PIL import Image,ImageDraw
from epic import *
cv2.setNumThreads(1)
R=sys.argv[1];ks=[int(c) for c in sys.argv[2]]
C={1:('681년','의상대사 창건',SA),2:('신라 말','최치원, 가운루·우화루를 짓다',SA),3:('1018년','큰 절이 되다',SA),4:('1600년대','천왕문, 명부전을 짓다',AI),5:('1835년','큰불 뒤 다시 짓다',AI),6:('1900년대 초','연수전을 다시 짓다',AI),7:('2025년','산불 전의 고운사',AI)}
Z={1:(330,1000,1.42,1.0),2:(610,1080,1.38,1.04),3:(420,1130,1.0,1.25),4:(800,1480,1.36,1.0),5:(430,1150,1.26,1.02),6:(215,880,1.4,1.0),7:(590,960,1.3,1.0)}
e=lambda t:t*t*(3-2*t)
for k in ks:
 c=cv2.VideoCapture(f'{R}/3_영상/0{k}_고친것.mp4');F=[]
 while 1:
  o,x=c.read()
  if not o:break
  F.append(x)
 b,l,s=C[k];A=cap(b,l,s,zl=60 if k==2 else 66);cx,cy,z0,z1=Z[k]
 P=subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p e{k}.mp4'.split(),stdin=subprocess.PIPE)
 for i in range(120):
  q=min(i*1.6,len(F)-1.001);j=int(q);a=q-j;x=cv2.addWeighted(F[j],1-a,F[j+1],a,0)
  t=i/119;z=z0+(z1-z0)*(.3*t+.7*e(t));M=np.float32([[1.5*z,0,cx-cx*z],[0,1.5*z,cy-cy*z]])
  y=cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)[...,::-1].astype(np.float32);y=np.clip(y+.3*(y-cv2.GaussianBlur(y,(0,0),2)),0,255);y=grade(y)
  if i<7:y=y+(255-y)*np.array([1,.86,.6])*.5*(1-i/7)**2
  if i>70 and k in NEW:
   L=Image.new('RGBA',(W,H));d=ImageDraw.Draw(L)
   for n in NEW[k]:tag(d,(N[n][0]*.9375-cx)*z+cx,(N[n][1]*.9375-cy)*z+cy,n,34)
   y=over(y,np.asarray(L).astype(np.float32),min(1,(i-70)/8))
  y=over(y,A,min(1,i/6));P.stdin.write(y.clip(0,255).astype(np.uint8).tobytes())
 P.stdin.close();P.wait()
