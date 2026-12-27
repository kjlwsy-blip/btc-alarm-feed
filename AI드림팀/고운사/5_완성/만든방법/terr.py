import numpy as np,cv2,subprocess,sys,math
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1)
D=cv2.GaussianBlur(np.load('dem/Db.npy'),(0,0),1.2);T=np.load('dem/s2b.npy').transpose(1,2,0).astype(np.float32)
gy,gx=np.gradient(D,10.);n=np.sqrt(gx*gx+gy*gy+1);sh=np.clip((gx*.55+gy*.45+.7)/n/.7,.3,1.7)
T=255*np.clip(T/255*1.25,0,1)**.8;T=T*.55+T.mean(2,keepdims=True)*.45*np.array([1.04,1.02,.9]);rng=np.random.default_rng(1);T=T*(1+0*cv2.GaussianBlur(rng.standard_normal(T.shape[:2]).astype(np.float32),(0,0),.7)[...,None]*1.6)*1.05;T=T*(.35+.65*sh)[...,None]
W,H=1080,1920;px,py=2564.2,2715.8;z0=float(D[int(py),int(px)]);S=np.linspace(0,1,2200)**1.8*2600+15
def frame(k,N=150):
 t=k/(N-1);t=t*t*(3-2*t)*.6+t*.4;az=math.radians(-22+48*t);R=165*(540/165)**t
 # az 0 = camera to the west looking east up the valley
 cx,cy=px-R*math.cos(az),py+R*math.sin(az);zc=z0+860*(2450/860)**t;hd=math.atan2(py-cy,px-cx);foc=1500.
 x=(np.arange(W)-W/2)/foc;dx=np.cos(hd)-x*np.sin(hd);dy=np.sin(hd)+x*np.cos(hd)
 mx=(cx+S[:,None]*dx).astype(np.float32);my=(cy+S[:,None]*dy).astype(np.float32)
 h=cv2.remap(D,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
 h=h-(S[:,None]*10)**2/1.27e7
 hz=H*.57-foc*(zc-z0)/(R*10)
 ys=hz+foc*(zc-h)/(S[:,None]*10);ys[(mx<0)|(my<0)|(mx>4778)|(my>5198)]=1e9
 cm=np.minimum.accumulate(ys,0);out=np.zeros((H,W,3),np.float32);r=np.arange(H)
 sky=np.clip(r/max(hz,1),0,1)[:,None,None];out[:]=np.array([120,165,215])*(1-sky)+np.array([214,226,234])*sky
 idx=np.stack([np.searchsorted(-cm[:,c],-r.astype(float)) for c in range(W)],1);ok=idx<len(S);i=np.minimum(idx,len(S)-1);c=np.arange(W)[None]
 a=cm[np.maximum(i-1,0),c];b=cm[i,c];f=np.where(i>0,np.clip((a-r[:,None])/np.maximum(a-b,1e-6),0,1),0);f[a>1e8]=1
 d=S[np.maximum(i-1,0)]*(1-f)+S[i]*f
 col=cv2.remap(T,(cx+d*dx).astype(np.float32),(cy+d*dy).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
 fg=(1-np.exp(-np.maximum(d-120,0)/1150))[...,None]*.85
 col=col*(1-fg)+np.array([200,215,226])*fg
 return np.clip(np.where(ok[...,None],col,out),0,255).astype(np.uint8)
if __name__=='__main__':
 if sys.argv[1]=='t':
  cv2.imwrite('terr.jpg',np.hstack([cv2.resize(frame(k),(540,960),interpolation=3)[...,::-1] for k in (0,75,149)]))
 else:
  p=subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 14 -pix_fmt yuv420p {sys.argv[1]}'.split(),stdin=subprocess.PIPE)
  with ProcessPoolExecutor() as e:
   for x in e.map(frame,range(150)):p.stdin.write(x.tobytes())
  p.stdin.close();p.wait()
