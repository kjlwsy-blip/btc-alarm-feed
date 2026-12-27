# 직접 만든 배경음악 (표본 음원 없음): 낮은 지속음, 뜯는 현 소리, 종소리
import numpy as np,wave
sr=48000;L=52*sr;o=np.zeros((L+6*sr,2));rng=np.random.default_rng(7);t=np.arange(L)/sr
def add(x,s,g,p):
 i=int(s*sr);x=x[:len(o)-i];o[i:i+len(x),0]+=x*g*(1-p);o[i:i+len(x),1]+=x*g*p
def pluck(f,d=3.2):
 from scipy.signal import lfilter
 N=int(sr/f);n=int(d*sr);x=np.zeros(n);b=rng.uniform(-1,1,N);x[:N]=np.convolve(np.r_[b,b],np.ones(6)/6)[N:2*N]
 a=np.zeros(N+2);a[0]=1;a[N]=-.498;a[N+1]=-.498;y=lfilter([1],a,x);return y/abs(y).max()*np.minimum(1,(n-np.arange(n))/4000)
def bell(f,d=6):
 u=np.arange(int(d*sr))/sr;return sum(a*np.exp(-u/q)*np.sin(2*np.pi*f*r*u) for r,a,q in((1,1,2.6),(1.006,.6,2.4),(2.02,.45,1.5),(2.76,.3,.9),(4.1,.12,.5)))*np.minimum(1,u/.006)
M=lambda m:440*2**((m-69)/12)
env=np.minimum(1,t/3)*np.minimum(1,(52-t)/4)
for k,m in enumerate((38,45,50,57)):
 for dt in(-.12,.12):
  x=np.sin(2*np.pi*(M(m)+dt)*t)*(.6+.4*np.sin(2*np.pi*t/(9+k*2)+k))*env;add(x,0,.05/(1+k*.35),.5+dt*2)
S=[62,65,67,69,72,74,77]
P=[0,2,3,2,4,3,2,0, 1,3,4,5,4,3,2,3, 4,5,6,5,4,3,4,2, 3,2,1,0,2,1,0,0]
s=1.
for i,p in enumerate(P):
 if s>47:break
 if 35<s<43:s+=(1.,1.5,.5,1.)[i%4]*1.15;continue
 add(pluck(M(S[p])),s,.17 if i%4 else .22,.38+.24*((i*5)%7)/6)
 if i%4==0:add(pluck(M(S[p]-24+(0 if p else 0)),4),s,.14,.5)
 s+=(1.,1.5,.5,1.)[i%4]*1.15
for a in(.2,28,36,43.2,48):add(bell(146.8),a,.17,.5)
u=np.clip((t-35.5)/2,0,1)*np.clip((43-t)/2,0,1)
for q,a in((M(26),.10),(M(27),.05),(M(33),.05)):add(np.sin(2*np.pi*q*t+.6*np.sin(2*np.pi*.7*t))*u,0,a,.5)
r=np.convolve(rng.standard_normal(L),np.ones(90)/90,'same');add(r*u*(.7+.3*np.sin(2*np.pi*.35*t)),0,.35,.5)
for d,g in((.11,.28),(.23,.2),(.37,.14),(.53,.09)):
 n=int(d*sr);o[n:]+=o[:-n][:,::-1]*g
o=o[:L];o[-3*sr:]*=np.linspace(1,0,3*sr)[:,None];o*=.6/abs(o).max()
w=wave.open('bgm.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
