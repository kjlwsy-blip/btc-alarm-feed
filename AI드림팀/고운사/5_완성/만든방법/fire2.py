import cv2,numpy as np,subprocess
from concurrent.futures import ProcessPoolExecutor
from epic import grade,cap,over,AI
cv2.setNumThreads(1);W,H=1080,1920
L=lambda n:cv2.resize(cv2.imread(n)[...,::-1],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
A,Fi,As=L('i8.png'),L('fire.png'),L('ash.png');rng=np.random.default_rng(5)
def noise(s,h=H*2,w=W+600):
 o=0
 for k in range(5):o=o+cv2.resize(rng.standard_normal((max(3,int(h/s*2**k)),max(3,int(w/s*2**k)))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)/2**k
 return (o-o.min())/(o.max()-o.min())
n1,n2,n3=noise(500),noise(260),noise(60)
hot=np.clip((Fi[...,0]-Fi[...,2]*1.6-70)/90,0,1);hot=cv2.GaussianBlur(cv2.dilate(hot,np.ones((9,9))),(0,0),5)
X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
E=[(rng.uniform(0,W),rng.uniform(300,1700),rng.uniform(80,260),rng.uniform(-40,90),rng.uniform(0,6)) for _ in range(170)]
c1,c2=cap('2025년 3월 25일','산불이 덮치다',AI,zb=98),cap('21동이 불타고','대웅보전 등 9동이 남다',AI,zb=98)
def roll(n,dy,dx=0):
 a=int(min(abs(dy),H-1));b=int(min(abs(dx),599));return n[a:a+H,b:b+W]
def fr(k):
 t=k/30
 w=(roll(n3,t*350)-.5)*hot*34;f=cv2.remap(Fi,X+w,Y+np.abs(w)*.9,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
 fl=1+hot[...,None]*(roll(n2,t*370)[...,None]-.5)*1.1+.05*np.sin(t*19)*hot[...,None];f=f*fl
 x=A*(1-.35*ss(0,1.2,t))+np.array([40,14,0])*ss(0,1.2,t)
 m=ss(0,.18,(ss(.3,2.3,t)*1.45-.1)-(Y/H*.75+n2[:H,:W]*.4))[...,None];x=x*(1-m)+f*m
 b=ss(4.0,5.1,t);x=x*(1-b)+As*b
 e=ss(.8,2.,t)*(1-ss(4.0,4.8,t))
 if e>0:
  o=np.zeros((H,W,3),np.float32)
  for a,y,v,u,p in E:
   yy=(y-v*t)%H;xx=(a+u*t+14*np.sin(t*3+p))%W;cv2.circle(o,(int(xx),int(yy)),2,(255,170,70),-1)
  x=x+(o+cv2.GaussianBlur(o,(0,0),5)*1.6)*e
 s=.38*ss(.4,1.8,t)*(1-ss(5.2,6.2,t))+.55*np.exp(-((t-4.5)/.55)**2)+.12*ss(5,6,t)
 d=((.35+.65*ss(.3,.75,roll(n1,t*170,t*60)*.7+roll(n2,t*230,t*30)*.3))*s*1.1).clip(0,.94)[...,None];c=np.array([88,72,62])*(1-b)+np.array([165,166,168])*b
 x=x*(1-d)+c*d
 z=1+.16*ss(0,4.6,t)*(1-ss(4.55,4.6,t))+(.22*(1-ss(4.6,7.4,t)) if t>4.6 else 0);cx,cy=(560,900) if t<4.6 else (565,860)
 sh=(3*np.sin(t*31)+2*np.sin(t*47))*ss(1,2,t)*(1-ss(3.8,4.4,t))
 x=cv2.warpAffine(x.astype(np.float32),np.float32([[z,0,cx-cx*z+sh],[0,z,cy-cy*z+sh*.6]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);x=grade(x,.6)
 for l,a in((c1,ss(.1,.4,t)*(1-ss(4.3,4.6,t))),(c2,ss(4.7,5.,t))):al=l[...,3:]/255*a;x=x*(1-al)+l[...,:3]*al
 return x.clip(0,255).astype(np.uint8).tobytes()
if __name__=='__main__':
 P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p ef.mp4'.split(),stdin=subprocess.PIPE)
 with ProcessPoolExecutor(3) as e:
  for r in e.map(fr,range(210),chunksize=2):P.stdin.write(r)
 P.stdin.close();P.wait()
