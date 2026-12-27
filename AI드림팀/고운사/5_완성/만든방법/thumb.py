import sys,numpy as np,cv2,epic
from PIL import Image,ImageDraw
A,B=[np.asarray(Image.open(n).convert('RGB')).astype(np.float32) for n in('i8.png','fire.png')]
def make(w,h,box,out,texts,xc):
 a,b=[cv2.resize(i[box[1]:box[3],box[0]:box[2]],(w,h),interpolation=cv2.INTER_CUBIC) for i in(A,B)]
 yy,xx=np.mgrid[0:h,0:w].astype(np.float32);L=xx-(w*.53+(h/2-yy)*.16)
 m=np.clip(L/6+.5,0,1)[...,None];x=np.clip((a-128)*1.12+138,0,255)*(1-m)+np.clip((b-110)*1.2+128,0,255)*m
 x+=np.exp(-(L/5)**2)[...,None]*np.array([255,215,130])+np.exp(-(L/38)**2)[...,None]*np.array([120,70,15])
 x*=(1-.62*np.clip(1-yy/(h*(.42 if h>w else .75)),0,1)**.8)[...,None]
 epic.W,epic.H=(2*xc,h);epic.yy,epic.xx=np.mgrid[0:h,0:w].astype(np.float32);epic.W=2*xc
 i=Image.fromarray(x.clip(0,255).astype(np.uint8)).convert('RGBA')
 def g(y,t,z,gold=True):
  W=epic.W;epic.H=h
  # full() in gold() needs real width
  s=epic.np.full;epic.np.full=lambda sh,v:s((h,w,3),v)
  try:epic.gold(i,y,t,z,gold)
  finally:epic.np.full=s
 for t in texts:g(*t)
 ImageDraw.Draw(i).text((w-24,h-(150 if h>w else 26)),'AI로 재현한 모습',font=epic.S(30 if h>w else 22),anchor='rm',fill='white',stroke_width=3,stroke_fill=(20,20,20))
 i.convert('RGB').save(out,quality=93)
o=sys.argv[1]
make(1080,1920,(0,0,1152,2048),o+'/썸네일_세로_쇼츠용.jpg',[(330,'천년고찰',150,False),(530,'고운사',270),(715,'1300년의 이야기',88,False)],540)
make(1280,720,(0,740,1152,1388),o+'/썸네일_가로.jpg',[(105,'천년고찰',96,False),(262,'고운사',210),(400,'1300년의 이야기',62,False)],640)
