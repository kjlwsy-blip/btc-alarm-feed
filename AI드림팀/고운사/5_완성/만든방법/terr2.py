import sys,re,math,subprocess,numpy as np
from concurrent.futures import ProcessPoolExecutor
src=open('terr.py').read().split("if __name__")[0]
src=src.replace('def frame(k,N=150):','def frame(k,cam):').replace(re.search(r' t=k/\(N-1\).*?\n',src)[0],' az,R,up=cam(k)\n').replace(re.search(r'zc=z0\+.*?;hd',src)[0],'zc=z0+up;hd')
src=src.replace('np.array([120,165,215])*(1-sky)+np.array([214,226,234])*sky','np.array([86,110,160])*(1-sky)+np.array([250,222,186])*sky').replace('np.array([200,215,226])*fg','np.array([232,212,188])*fg').replace('(.35+.65*sh)[...,None]','(.2+.8*sh)[...,None]*np.array([1.08,1.0,.88],np.float32)')
src=src.replace('W,H=1080,1920;','T=T.astype(np.float32);W,H=1080,1920;')
exec(src)
from epic import grade,cap,over,gold,Image
e=lambda t:t*t*(3-2*t)
def cin(k):
 t=1-(1-k/119)**2.2;return math.radians(48-66*t),900*(230/900)**t,3300*(1000/3300)**t
def cout(k):
 t=k/269;t=.35*t+.65*e(t);return math.radians(-24+62*t),165*(640/165)**t,860*(2800/860)**t
A=cap('고운사','천년고찰','',banner=False,y=560,zb=250,zl=96,cr=True);A2=cap('의성 등운산','1300년의 이야기',None,banner=False,y=300,zb=64,zl=50)
B=cap('등운산과 의성의 산',None,'산불 전 실제 지형 (2024년 5월 위성사진)',y=390,zb=84,cr=True,mark=True);C=cap('2030년 복원 목표',None,None,y=850,zb=110,cr=True,mark=True);I=Image.fromarray(C.astype(np.uint8),'RGBA');gold(I,730,'2025년 3월 산불로 21동 소실',62,False);C=np.asarray(I).astype(np.float32)
s=lambda a,b,x:e(min(1,max(0,(x-a)/(b-a))))
def fin(k):
 x=grade(frame(k,cin).astype(np.float32))*s(0,6,k);return over(over(x,A,s(16,40,k)),A2,s(40,60,k)).clip(0,255).astype(np.uint8).tobytes()
def fout(k):
 x=grade(frame(k,cout).astype(np.float32));d=s(148,176,k);x=x*(.0+s(0,14,k))*(1-.66*d)
 return (over(over(x,B,s(6,20,k)*(1-s(140,152,k))),C,s(160,184,k))*(1-s(258,269,k))).clip(0,255).astype(np.uint8).tobytes()
if __name__=='__main__':
 import cv2
 if sys.argv[1]=='t':
  cv2.imwrite('tt.jpg',np.hstack([cv2.resize(np.frombuffer(f(k),np.uint8).reshape(1920,1080,3),(400,711),interpolation=3)[...,::-1] for f,k in((fin,10),(fin,45),(fin,110),(fout,40),(fout,135),(fout,230))]))
 else:
  f,n,o={'in':(fin,120,'e0.mp4'),'out':(fout,270,'e9.mp4')}[sys.argv[1]]
  P=subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p {o}'.split(),stdin=subprocess.PIPE)
  with ProcessPoolExecutor(4) as x:
   for r in x.map(f,range(n)):P.stdin.write(r)
  P.stdin.close();P.wait()
