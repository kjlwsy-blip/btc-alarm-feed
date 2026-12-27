# 직접 만든 웅장한 배경음악 (표본 음원 없음): 큰북, 현악 합주, 낮은 금관, 합창 느낌, 범종
import numpy as np,wave
from scipy.signal import butter,sosfilt,lfilter
sr=48000;T=55;L=T*sr;o=np.zeros((L+8*sr,2));rng=np.random.default_rng(11);M=lambda m:440*2**((m-69)/12)
def add(x,s,g,p=.5):
 i=int(s*sr);x=x[:len(o)-i];o[i:i+len(x),0]+=x*g*(1-p)*1.4;o[i:i+len(x),1]+=x*g*p*1.4
def lp(x,f,n=2):return sosfilt(butter(n,f,fs=sr,output='sos'),x)
def drum(f=52,d=2.2,h=1.):
 u=np.arange(int(d*sr))/sr;b=np.sin(2*np.pi*(f*u+f*.9*.05*(1-np.exp(-u/.05))))*np.exp(-u/.55);c=lp(rng.standard_normal(len(u)),700)*np.exp(-u/.05)*1.6;return np.tanh((b*1.4+c)*h)
def bell(f=110,d=8):
 u=np.arange(int(d*sr))/sr;return sum(a*np.exp(-u/q)*np.sin(2*np.pi*f*r*u) for r,a,q in((1,1,3.4),(1.005,.7,3.1),(2.01,.5,2),(2.74,.35,1.2),(4.07,.15,.6)))*np.minimum(1,u/.005)
def sec(m,d,a,r,cut,v=7):
 n=int((d+r)*sr);u=np.arange(n)/sr;y=0
 for k in range(v):
  f=M(m)*2**(rng.uniform(-9,9)/1200);ph=2*np.pi*f*u+.12*np.sin(2*np.pi*rng.uniform(4.6,5.6)*u+k)+rng.uniform(0,6);y=y+sum(np.sin(h*ph)/h for h in range(1,9) if h*f<9000)
 return lp(y/v,cut)*np.minimum(1,u/a)*np.clip((d+r-u)/r,0,1)
def pluck(f,d=2.6):
 N=int(sr/f);n=int(d*sr);x=np.zeros(n);x[:N]=np.convolve(rng.uniform(-1,1,N*2),np.ones(5)/5,'same')[:N];a=np.zeros(N+2);a[0]=1;a[N]=a[N+1]=-.4982;y=lfilter([1],a,x);return y/abs(y).max()
def chord(s,d,ns,g,cut=1800,a=.5):
 for i,m in enumerate(ns):add(sec(m,d,a,1.2,cut),s,g,.25+.5*i/max(1,len(ns)-1))
# 0-4 산맥으로 내려오는 첫 화면
add(bell(98),0,.55);chord(0,3.4,(38,50,57,62),.13,900,1.6);chord(1.2,2.6,(45,65,69,74),.10,2200,1.5)
for k,s in enumerate(np.linspace(2.2,3.9,9)):add(drum(60,.8),s,.10+.05*k)
# 4-32 짓는 장면: 4초마다 큰북과 화음
P=[(38,50,57,62,65),(34,46,58,62,65),(41,53,57,60,65),(36,48,55,60,64),(38,50,57,62,69),(34,46,58,65,70),(43,55,58,62,70)]
S=(62,65,67,69,72,74,77,81)
for i,c in enumerate(P):
 s=4+4*i;g=.075+.011*i;chord(s,3.7,c,g,1100+260*i,.25);add(drum(46,3,1.2),s,.75);add(sec(c[0],3.6,.08,.6,420,5),s,.20+.01*i)
 for b,q in((1,.28),(1.5,.2),(2,.45),(3,.32),(3.25,.22),(3.5,.36),(3.75,.42)):add(drum(62 if b%1 else 54,1),s+b,q*(.6+.07*i),.35+.3*(b%1))
 for j in range(16):add(pluck(M(c[1+j%4]+12)),s+j*.25,.055+.006*i,.3+.4*(j%2))
 mel=[(0,4),(1.5,5),(2,3),(3,2)] if i%2==0 else [(0,2),(1,3),(2,5),(3,4)]
 if i>1:
  for b,m in mel:add(sec(S[m],.9,.09,.7,2600,5),s+b,.075+.012*i,.55)
# 32-39 이름 장면: 가장 밝고 큰 화음
add(drum(44,3,1.4),32,.8);add(bell(147),32,.3);chord(32,3.3,(38,50,57,62,66,69,74),.14,3200,.2);chord(35.5,2.8,(43,55,59,62,67,71,74),.13,3000,.2)
for b in(1.75,2.75,3.5,4.5,5.25,5.75,6.25,6.5):add(drum(56,1),32+b,.35)
for b,m in((0,5),(1.75,6),(3.5,7),(5.2,6)):add(sec(S[m]+(0 if m!=6 else -1),1.5,.1,.8,3200),32+b,.13)
# 39-46 산불: 음악이 끊기고 낮은 울림
t=np.arange(7*sr)/sr;v=np.clip(t/1.,0,1)*np.clip((5.2-t)/1.2,0,1)
add(drum(38,4,1.6),39,.9);add(lp(rng.standard_normal(len(t)),260,2)*v*(.8+.2*np.sin(9*t)),39,.75);add(np.sin(2*np.pi*36.7*t+1.2*np.sin(2*np.pi*.6*t))*v,39,.22);chord(39.4,3.6,(38,39,45,51),.09,800,1.5)
for s in(40.3,41.3,42.1,42.8,43.3):add(drum(42,1.6),s,.5)
add(bell(98),44,.5);add(sec(69,1.6,.5,1.2,1500,2),44.4,.10)
# 46-56 산줄기: 다시 일어서는 큰 마무리
for s,c,g in((46,(38,50,57,62,65),.10),(48.5,(34,46,58,62,65,70),.125),(51,(36,48,55,60,64,72),.14),(53,(38,50,57,62,66,69,74),.15)):
 chord(s,2.4,c,g,2600,.35);add(drum(45,3,1.2),s,.7);add(sec(c[0],2.3,.1,.6,420,5),s,.24)
 if s<53:
  for b in(1,1.5,2,2.25):add(drum(58,1),s+b,.36)
for s,m in((46,69),(47.2,72),(48.5,74),(49.8,77),(51,76),(52,79),(53,81)):add(sec(m,1.1 if m<81 else 2.2,.1,.8,3000),s,.15)
add(bell(98),53,.55)
n=int(2.6*sr);ir=rng.standard_normal((n,2))*np.exp(-np.arange(n)/sr/.62)[:,None];ir=sosfilt(butter(2,3800,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
from scipy.signal import fftconvolve
o=o[:L];o=o+.33*np.stack([fftconvolve(o[:,c],ir[:,c])[:L] for c in(0,1)],1);o=sosfilt(butter(2,28,'high',fs=sr,output='sos'),o,axis=0)
o[-int(1.6*sr):]*=np.linspace(1,0,int(1.6*sr))[:,None]**1.3;o=np.tanh(o/np.percentile(abs(o),99.7)*.85)*.9
w=wave.open('epic.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
r=[round(20*np.log10(np.sqrt((o[int(k*sr):int((k+2)*sr)]**2).mean())+1e-9),1) for k in range(0,54,2)];print(r)
