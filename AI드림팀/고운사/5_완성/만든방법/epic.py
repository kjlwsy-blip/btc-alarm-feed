import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from caps2 import N,NEW,CR,SA,AI,S,K,tag
F=lambda s:ImageFont.truetype('font/serif.ttf',s)
W,H=1080,1920
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(1-.42*np.clip(((xx/W-.5)**2*1.5+(yy/H-.52)**2*1.5)*1.5,0,1))[...,None]
_w=np.array([.03,.008,-.03],np.float32);_c=np.array([-.012,.0,.018],np.float32);VG=VG.astype(np.float32)
def grade(x,warm=1.):
 v=np.clip(x.astype(np.float32)/255,0,1);v=v*.45+(v*v*(3-2*v))*.55;l=v.mean(2,keepdims=True)
 return np.clip((v+l*(_w*np.float32(warm)-_c)+_c)*VG*np.float32(1.2),0,1)*np.float32(255)
def gold(i,y,t,z,g=True):
 f=F(z);m=Image.new('L',i.size);ImageDraw.Draw(m).text((W/2,y),t,font=f,anchor='mm',fill=255)
 assert ImageDraw.Draw(m).textlength(t,font=f)<1030,t
 b=Image.new('L',i.size);ImageDraw.Draw(b).text((W/2,y+4),t,font=f,anchor='mm',fill=255,stroke_width=6);b=b.filter(ImageFilter.GaussianBlur(7)).point(lambda v:min(255,int(v*1.5)))
 i.alpha_composite(Image.merge('RGBA',[Image.new('L',i.size,c) for c in(14,9,4)]+[b]))
 e=Image.new('L',i.size);ImageDraw.Draw(e).text((W/2,y),t,font=f,anchor='mm',fill=255,stroke_width=3);i.alpha_composite(Image.merge('RGBA',[Image.new('L',i.size,c) for c in(30,18,6)]+[e]))
 q=np.clip((yy-(y-z*.5))/z,0,1)[...,None];c=(np.array([255,246,205])*(1-q)+np.array([222,160,62])*q) if g else np.full((H,W,3),250.)
 i.alpha_composite(Image.fromarray(np.dstack([c,np.asarray(m)]).astype(np.uint8),'RGBA'))
def cap(big,line,s=None,cr=False,banner=True,y=372,zb=112,zl=66,mark=False):
 i=Image.new('RGBA',(W,H))
 if banner:gold(i,268,'의성군 고운사 · 천년고찰',40);d=ImageDraw.Draw(i);d.line((330,300,750,300),fill=(225,180,95,220),width=2)
 gold(i,y,big,zb)
 if line:gold(i,y+zb*.5+zl*.75,line,zl,False)
 d=ImageDraw.Draw(i)
 if s:d.text((W/2,y+zb*.5+(zl*1.88 if line else 34)),s,font=S(32),anchor='mm',fill=(255,240,200),stroke_width=4,stroke_fill=K)
 if mark:tag(d,540,1030,'고운사',38);d.polygon([(526,1062),(554,1062),(540,1084)],fill=(235,205,130))
 if cr:d.multiline_text((540,1450),CR,font=S(24),anchor='mm',align='center',spacing=8,fill='white',stroke_width=3,stroke_fill=K)
 return np.asarray(i).astype(np.float32)
def over(x,l,a=1.):
 r=np.flatnonzero(l[...,3].any(1))
 if not len(r):return x
 p,q=r[0],r[-1]+1;x=np.array(x,np.float32);al=l[p:q,:,3:]*np.float32(a/255);x[p:q]=x[p:q]*(1-al)+l[p:q,:,:3]*al;return x
