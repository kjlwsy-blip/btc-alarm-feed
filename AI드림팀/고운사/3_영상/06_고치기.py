import sys;from 날씨_도구 import *
R=sys.argv[1];F=load(R+'/3_영상/받은원본/06_플로우원본.mp4');G=load(R+'/3_영상/받은원본/05_플로우원본.mp4')
A,B=still(R+'/2_이미지/6_1840년.png'),still(R+'/2_이미지/7_1904년.png')
yy=np.arange(H,dtype=np.float32)[:,None,None];top=1-ss(440,500,yy)
cy=poly([[(150,568),(364,568),(364,742),(334,850),(266,1004),(26,1004)]],5)
bl=lambda m,r:f(Image.fromarray((np.clip(m,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)))
site=np.zeros((H,W),np.float32);site[525:640,98:236]=1
D=np.clip(bl((abs(A-B).max(2)>.07)*site,4)*3,0,1)[...,None]
plot=poly([[(108,608),(121,578),(140,560),(192,560),(199,606),(196,612),(108,618)]],2)
dirt=np.zeros_like(A);T=A[848:916,104:156];dirt[556:624,104:208]=np.concatenate([T,T[:,::-1]],1)
wall=poly([[(105,606),(118,578),(122,580),(114,604),(200,600),(200,614),(105,621)]],1)
base=f(G[2]);bx=(96,452,186,508)
def sk(s,sc,x0,yb):
 s=int(s);c=f(G[s])[bx[1]:bx[3],bx[0]:bx[2]];b=base[bx[1]:bx[3],bx[0]:bx[2]]
 m=np.clip((abs(c-b).max(2)-.10)*7,0,1);w,h=int(90*sc),int(56*sc)
 r=lambda a:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).resize((w,h),1),np.float32)/255
 o=np.zeros((H,W,3),np.float32);q=np.zeros((H,W,1),np.float32);o[yb-h:yb,x0:x0+w]=r(c);q[yb-h:yb,x0:x0+w,0]=r(m);return o,q
wx=Wx(41,autumn=(.3,1.3,3.9,4.9),night=(4.3,4.9,5.6,6.2),snow=(5.7,6.2,6.5,7.3),birds=1.5,fog=[(-1,0,.2,1,.35)])
st=lambda k,a:float(np.interp(k,[a,a+52,192],[5,48,125]))
def fn(k):
 x=f(F[k]);x=x*(1-top)+A*top;x=x*(1-cy)+A*cy
 x=x*(1-D)+A*D
 if k<142:
  m=plot*ss(10,30,k);x=x*(1-m)+dirt*m
  for a,sc,x0,yb in((44,.5,114,572),(24,.76,120,602),(62,.42,189,599)):
   if k>=a:o,q=sk(st(k,a),sc,x0,yb);x=x*(1-q)+o*q
  m=wall*np.clip((yy-(622-46*ss(60,104,k)))/3,0,1);x=x*(1-m)+B*m
 m=D*ss(114,138,k);x=x*(1-m)+B*m
 return wx(x,k/24)
if __name__=='__main__':
 render(fn,192,R+'/3_영상/06_고친것.mp4','fx6.jpg')
