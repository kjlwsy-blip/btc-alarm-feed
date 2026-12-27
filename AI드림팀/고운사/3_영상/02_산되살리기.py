import numpy as np,subprocess,sys
from PIL import Image,ImageFilter,ImageDraw
V,O=sys.argv[1:3];W,H,N=720,1280,192
raw=subprocess.run(['ffmpeg','-loglevel','error','-i',V,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3);N=len(F)
R=np.random.default_rng(4);f=lambda a:a.astype(np.float32)/255
A,B=f(F[0]),f(F[-1])
def noise(w,h,sc):
 o=np.zeros((h,w),np.float32)
 for s,a in sc:
  n=R.random((h//s+2,w//s+2)).astype(np.float32);o+=a*np.asarray(Image.fromarray(n).resize((w,h),3))
 o-=o.min();return o/o.max()
C=noise(W*4,H,[(400,1),(200,.5),(90,.25)]);G=noise(W*4,H,[(300,1),(140,.6),(60,.35),(25,.15)])
S=noise(W*2,H,[(60,1),(24,.6)])-.5
ss=lambda a,b,t:(lambda x:x*x*(3-2*x))(np.clip((t-a)/(b-a),0,1));bp=lambda a,b,c,d,t:ss(a,b,t)*(1-ss(c,d,t))
yy=np.arange(H,dtype=np.float32)[:,None];top=(1-ss(495,565,yy))*np.ones((H,W),np.float32)
bm=Image.new('L',(W,H),0);ImageDraw.Draw(bm).rectangle((436,470,665,690),fill=255)
box=np.asarray(bm.filter(ImageFilter.GaussianBlur(9)),np.float32)/255
M=np.maximum(top,box)[...,None]
Y,X=np.mgrid[0:H,0:W]
g0=A[570:700,20:180].mean((0,1));gs=np.array([f(F[k][570:700,20:180]).mean((0,1))/g0 for k in range(N)])
gs=np.array([gs[max(0,k-4):k+5].mean(0) for k in range(N)])
rx,ry,rl=R.random(420)*W*1.2,R.random(420)*H,R.integers(14,34,420)
bd=[(R.random()*110,R.random()*46,R.random()*6,R.random()*.6+.8) for _ in range(11)]
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',O],stdin=subprocess.PIPE)
P=[]
for k in range(N):
 t=k/24;v=f(F[k]);e=ss(3.3,4.6,t);q=ss(0,8,t)
 still=A*(1-q)+B*q
 # pagoda area appears during the night
 st=still*(1-box[...,None])+(A*(1-e)+B*e)*box[...,None]
 o=int(k*3)%W;d=S[:,o:o+W]*2.2*np.sin(np.pi*min(1,k/12)/2)*(1-ss(7.5,8,t))
 st=st[Y,np.clip(X+np.rint(d*(Y>75)).astype(int),0,W-1)]*gs[k]
 x=v*(1-M)+st*M
 o=int(W*3-t*130);x=x*(1-.34*np.clip((C[:,o:o+W]-.45)*3,0,1)*ss(0,.5,t)*(1-ss(7.3,8,t)))[...,None]
 r=bp(.8,1.3,2.8,3.3,t);x=x*(1-.3*r)+r*.3*x.mean(2,keepdims=True)*np.array([.65,.72,.8])
 n=bp(3,3.7,4.3,5,t);x=x*(1-n)+n*(x.mean(2,keepdims=True)*.5+x*.5)*np.array([.40,.50,.80])
 fo=.42*r+.75*bp(4.6,5.2,5.6,6.7,t);o=int(W*3-t*150)
 a=(np.clip((G[:,o:o+W]-.3)*2,0,1)*fo*np.clip(yy/H*4-.3,0,1))[...,None];x=x*(1-a)+a*np.array([.86,.89,.91])
 if r>0:
  L=Image.new('L',(W,H),0);D=ImageDraw.Draw(L)
  for i in range(420):
   b=(ry[i]+t*1700)%(H+60)-30;c=(rx[i]-t*220)%(W*1.2);D.line((c,b,c-rl[i]*.13,b+rl[i]),fill=int(135*r))
  m=np.asarray(L.filter(ImageFilter.GaussianBlur(.6)),np.float32)[...,None]/255;x=x*(1-m)+m*.95
 im=Image.fromarray((np.clip(x,0,1)*255).astype('uint8'))
 if 5.2<t<7.6:
  D=ImageDraw.Draw(im);bx=-130+(t-5.2)*400
  for a,b,ph,z in bd:
   c=bx+a;h=330+b-(t-5.2)*28;w=8*z;u=np.sin(t*16+ph)*5*z
   D.line((c-w,h-u,c,h,c+w,h-u),fill=(238,240,234),width=2)
 p.stdin.write(im.tobytes())
 if k%16==8 or k==N-1:P.append(im.resize((360,640)))
p.stdin.close();p.wait()
w=Image.new('RGB',(360*7,1280))
for i,z in enumerate(P[:14]):w.paste(z,(i%7*360,i//7*640))
w.save('fx.jpg',quality=88);P=None
