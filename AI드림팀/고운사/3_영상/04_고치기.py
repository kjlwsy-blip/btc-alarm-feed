import sys;from 날씨_도구 import *
R=sys.argv[1];F=load(R+'/3_영상/받은원본/04_플로우원본.mp4');N=len(F)
A,B=still(R+'/2_이미지/4_1018년.png'),still(R+'/2_이미지/5_1700년.png')
rc=lambda a,b,c,d,e:poly([[(a,b),(c,b),(c,d),(a,d)]],e)
yard=poly([[(88,861),(318,861),(318,880),(262,1002),(30,1002)]],4)
pag=rc(432,522,612,664,8);sm=rc(284,556,388,652,6)
hill=poly([[(50,350),(245,350),(245,596),(190,612),(50,612)]],7)
cy=poly([[(150,570),(362,570),(362,740),(330,850),(262,1002),(30,1002)]],6)
yy=np.arange(H,dtype=np.float32)[:,None,None]
wx=Wx(11,snow=(.3,1.2,2.5,3.6),night=(3.5,4.1,4.6,5.3),fog=[(4.9,5.3,5.7,6.7,.6)],birds=5.5)
def fn(k):
 x=f(F[k]);e=ss(90,150,k);s=A*(1-e)+B*e
 for m in(yard,pag,sm):x=x*(1-m)+s*m
 y0=620-180*ss(36,112,k) if k<112 else 440-100*ss(114,140,k)
 w=np.clip((yy-y0)/14,0,1);x=x*(1-hill)+(A*(1-w)+B*w)*hill
 e=ss(172,187,k)*cy;x=x*(1-e)+B*e
 return wx(x,k/24)
render(fn,N,R+'/3_영상/04_고친것.mp4','fx4.jpg')
