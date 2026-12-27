import numpy as np,subprocess
from PIL import Image,ImageFilter,ImageDraw
W,H=720,1280
f=lambda a:np.asarray(a).astype(np.float32)/255
ss=lambda a,b,t:(lambda x:x*x*(3-2*x))(np.clip((t-a)/(b-a),0,1))
bp=lambda s,t:ss(s[0],s[1],t)*(1-ss(s[2],s[3],t)) if s else 0.
def load(v):
 r=subprocess.run(['ffmpeg','-loglevel','error','-i',v,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
 return np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
def still(p): return f(Image.open(p).convert('RGB').resize((W,H),3))
def poly(ps,fe):
 m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m)
 for q in ps:d.polygon(q,fill=255)
 return f(m.filter(ImageFilter.GaussianBlur(fe)))[...,None]
class Wx:
 def __init__(s,seed,rain=None,night=None,fog=(),snow=None,autumn=None,birds=None):
  s.R=np.random.default_rng(seed);s.a=dict(rain=rain,night=night,fog=fog,snow=snow,autumn=autumn,birds=birds);R=s.R
  s.C=s.noise(W*4,[(400,1),(200,.5),(90,.25)]);s.G=s.noise(W*4,[(300,1),(140,.6),(60,.35),(25,.15)]);s.T=s.noise(W,[(46,1),(20,.7)])
  s.r=(R.random(420)*W*1.2,R.random(420)*H,R.integers(14,34,420));s.s=(R.random(800)*W,R.random(800)*H,R.random(800)*2+.8,R.random(800)*6)
  s.b=[(R.random()*110,R.random()*46,R.random()*6,R.random()*.6+.8) for _ in range(11)];s.yy=np.arange(H,dtype=np.float32)[:,None]
 def noise(s,w,sc):
  o=np.zeros((H,w),np.float32)
  for q,a in sc:o+=a*np.asarray(Image.fromarray(s.R.random((H//q+2,w//q+2)).astype(np.float32)).resize((w,H),3))
  o-=o.min();return o/o.max()
 def __call__(s,x,t):
  A=s.a;au=bp(A['autumn'],t);sn=bp(A['snow'],t);r=bp(A['rain'],t);n=bp(A['night'],t);yy=s.yy
  if au>0:
   g=np.clip((x[...,1]-np.maximum(x[...,0]*.98,x[...,2]*1.15))*9,0,1)*np.clip(s.T*2.2-.35,0,1)*au
   h=np.clip(s.T[::-1]*1.6-.3,0,1)[...,None];l=x[...,1:2]
   c=l*(np.array([1.35,.92,.22])*(1-h)+np.array([1.3,.55,.2])*h);x=x*(1-.85*g[...,None])+c*.85*g[...,None]
  if sn>0:
   l=x.mean(2);cov=np.clip((l-.2)*2.6,0,1)*(yy>70)*sn*.8;x=x+(np.array([.93,.95,1.])*(.55+.5*l[...,None])-x)*cov[...,None]
  o=int(W*3-t*130);x=x*(1-.34*np.clip((s.C[:,o:o+W]-.45)*3,0,1)*ss(0,.5,t)*(1-ss(7.3,8,t)))[...,None]
  x=x*(1-.3*r)+r*.3*x.mean(2,keepdims=True)*np.array([.65,.72,.8])
  x=x*(1-n)+n*(x.mean(2,keepdims=True)*.5+x*.5)*np.array([.40,.50,.80])
  fo=.42*r+.2*sn+sum(q[4]*bp(q,t) for q in A['fog']);o=int(W*3-t*150)
  a=(np.clip((s.G[:,o:o+W]-.3)*2,0,1)*min(fo,.95)*np.clip(yy/H*4-.3,0,1))[...,None];x=x*(1-a)+a*np.array([.86,.89,.91])*(1-.6*n)
  if r>0 or sn>0:
   L=Image.new('L',(W,H),0);D=ImageDraw.Draw(L)
   if r>0:
    for X,Y,l in zip(*s.r):
     b=(Y+t*1700)%(H+60)-30;c=(X-t*220)%(W*1.2);D.line((c,b,c-l*.13,b+l),fill=int(135*r))
   if sn>0:
    for X,Y,z,p in zip(*s.s):
     b=(Y+t*150*z)%H;c=(X+np.sin(t*2+p)*12-t*30)%W;D.ellipse((c-z,b-z,c+z,b+z),fill=int(215*sn))
   m=f(L.filter(ImageFilter.GaussianBlur(.6)))[...,None];x=x*(1-m)+m*.95
  im=Image.fromarray((np.clip(x,0,1)*255).astype('uint8'));B=A['birds']
  if B is not None and B<t<B+2.4:
   D=ImageDraw.Draw(im)
   for a,b,ph,z in s.b:
    c=-130+(t-B)*400+a;h=330+b-(t-B)*28;w=8*z;u=np.sin(t*16+ph)*5*z;D.line((c-w,h-u,c,h,c+w,h-u),fill=(238,240,234),width=2)
  return im
def render(fn,N,out,sheet):
 p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE);P=[]
 for k in range(N):
  im=fn(k);p.stdin.write(im.tobytes())
  if k in range(4,N,16):P.append(im)
 p.stdin.close();p.wait();w=Image.new('RGB',(2160,1280*2//2))
 for i,z in enumerate(P[:12]):w.paste(z.resize((360,640)),(i%6*360,i//6*640))
 w.save(sheet,quality=88)
