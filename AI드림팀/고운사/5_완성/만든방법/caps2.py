from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
B=lambda s:ImageFont.truetype('font/900.ttf',s);S=lambda s:ImageFont.truetype('font/500.ttf',s)
K=(20,20,20,235);SA,AI='상상으로 되살린 모습','AI로 재현한 모습'
CR='지형: produced using Copernicus WorldDEM-30\n© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018\nprovided under COPERNICUS by the European Union and ESA; all rights reserved\n위성사진: contains modified Copernicus Sentinel data 2024'
def tag(d,x,y,t,s=28):
 f=B(s);w=d.textlength(t,font=f)/2+11;h=s*.72;d.rounded_rectangle((x-w,y-h,x+w,y+h),9,fill=(25,22,18,205),outline=(235,205,130,255),width=2);d.text((x,y-1),t,font=f,anchor='mm',fill=(255,246,220))
def cap(t,s=None,y=378,z=76,cr=False,mark=False):
 i=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(i)
 f=B(42);w=d.textlength('의성군 고운사 · 천년사찰',font=f)/2+30;d.rounded_rectangle((540-w,226,540+w,296),35,fill=(60,22,14,215),outline=(235,205,130,255),width=3);d.text((540,260),'의성군 고운사 · 천년사찰',font=f,anchor='mm',fill=(255,226,150))
 for l in t.split('\n'):
  assert d.textlength(l,font=B(z))<1000,l
  d.text((540,y),l,font=B(z),anchor='mm',fill='white',stroke_width=7,stroke_fill=K);y+=z*1.25
 if s:d.text((540,y-22),s,font=S(36),anchor='mm',fill=(255,240,200),stroke_width=4,stroke_fill=K)
 if mark:tag(d,540,1030,'고운사',38);d.polygon([(526,1062),(554,1062),(540,1084)],fill=(235,205,130))
 if cr:d.multiline_text((540,1450),CR,font=S(25),anchor='mm',align='center',spacing=8,fill='white',stroke_width=3,stroke_fill=K)
 return i
C={1:('681년\n의상대사 창건',SA),2:('신라 말 최치원,\n가운루와 우화루를 짓다',SA),3:('1018년\n큰 절이 되다',SA),4:('1600년대\n천왕문, 명부전을 짓다',AI),5:('1835년\n큰불 뒤 다시 짓다',AI),6:('1900년대 초\n연수전을 다시 짓다',AI),7:('2025년\n산불 전의 고운사',AI)}
N={'가운루':(680,1140),'우화루':(530,1090),'극락전':(338,1082),'낙서헌':(452,1032),'고운대암':(338,985),'만덕당':(392,1150),'연수전':(240,866),'대웅보전':(600,836),'종각':(602,958),'삼층석탑':(907,950),'나한전':(1022,905),'명부전':(172,606),'고금당':(598,722),'고불전':(795,1448),'천왕문':(900,1560)}
NEW={2:['가운루','우화루'],3:['극락전'],4:['천왕문','명부전'],6:['연수전'],7:['대웅보전','종각']}
if __name__=='__main__':
 for k,(t,s) in C.items():
  cap(t,s).save(f'c{k}.png');i=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(i)
  for n in NEW.get(k,[]):tag(d,N[n][0]*.9375,N[n][1]*.9375,n,34)
  i.save(f'n{k}.png')
 cap('고운사의 건물들',AI,410).save('c8.png')
 cap('2025년 3월 25일\n산불이 덮치다',AI).save('cf1.png');cap('21동이 불타고\n대웅보전 등 9동이 남다',AI).save('cf2.png')
 cap('등운산과 의성의 산','산불 전 실제 지형 (2024년 5월 위성사진)',410,cr=True,mark=True).save('c9.png')
 cap('2025년 3월 산불로 21동 소실\n2030년 복원 목표',None,830,70,True,True).save('c10.png')
