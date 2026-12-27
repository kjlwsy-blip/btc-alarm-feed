import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw
from caps2 import N,tag
from epic import cap as CAP,grade,over,AI
V=sys.argv[1];c=cv2.VideoCapture(V);F=[]
while 1:
 o,x=c.read()
 if not o:break
 F.append(x)
g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in F];p0=cv2.goodFeaturesToTrack(g[0],900,.01,12);p=p0;M=[np.eye(3)[:2]];ok=np.ones(len(p0),bool)
for a,b in zip(g,g[1:]):
 p,s,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(21,21));ok&=s[:,0]>0;m,_=cv2.findHomography(p0[ok],p[ok],cv2.RANSAC,2);M.append(m)
M[0]=np.eye(3);print('drift',M[-1].round(3).tolist())
cap=CAP('고운사의 건물들',None,AI,y=390,zb=88)
P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p e8.mp4'.split(),stdin=subprocess.PIPE)
O=['천왕문','고불전','가운루','우화루','만덕당','극락전','낙서헌','고운대암','종각','대웅보전','연수전','나한전','삼층석탑','고금당','명부전']
for k in range(210):
 q=min(k*.91,190.99);i=int(q);a=q-i;x=cv2.addWeighted(F[i],1-a,F[i+1],a,0)
 z=1.5*(1+.1*k/209);T=np.array([[z,0,-(720*z-1080)*.45],[0,z,-(1280*z-1920)*.5],[0,0,1]])
 im=cv2.warpPerspective(x,T,(1080,1920),flags=cv2.INTER_CUBIC)[...,::-1]
 L=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(L);H=T@M[i]
 for j,n in enumerate(O):
  if k<8+j*7:continue
  u=H@np.array([N[n][0]*.625,N[n][1]*.625,1]);tag(d,u[0]/u[2],u[1]/u[2],n,29)
 y=grade(im.astype(np.float32))
 for l in(np.asarray(L).astype(np.float32),cap):al=l[...,3:]/255;y=y*(1-al)+l[...,:3]*al
 P.stdin.write(y.clip(0,255).astype(np.uint8).tobytes())
P.stdin.close();P.wait()
