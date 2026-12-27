from PIL import Image,ImageDraw,ImageFont
B=lambda s:ImageFont.truetype('font/900.ttf',s);S=lambda s:ImageFont.truetype('font/500.ttf',s)
SA,AI='상상으로 되살린 모습','AI로 재현한 모습'
C={1:('681년\n의상대사 창건',SA),2:('신라 말 최치원,\n가운루와 우화루를 짓다',SA),3:('1018년\n큰 절이 되다',SA),4:('1600년대\n천왕문, 명부전을 짓다',AI),5:('1835년\n큰불 뒤 다시 짓다',AI),6:('1900년대 초\n연수전을 다시 짓다',AI),7:('2025년\n산불 전의 고운사',AI),8:('천년고찰\n의성 고운사',AI),9:('등운산과\n의성의 산',None),10:('2025년 3월 산불로 21동 소실\n2030년 복원 목표',None)}
CR='실제 지형 자료: produced using Copernicus WorldDEM-30\n© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018\nprovided under COPERNICUS by the European Union and ESA; all rights reserved\n위성사진(2024년 5월): contains modified Copernicus Sentinel data 2024'
for k,(t,s) in C.items():
 i=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(i);z=70 if k==10 else 88;y=820 if k==10 else 318
 for l in t.split('\n'):
  f=B(z);w=d.textlength(l,font=f);assert w<1000,(l,w)
  d.text((540,y),l,font=f,anchor='mm',fill='white',stroke_width=7,stroke_fill=(20,20,20,235));y+=z*1.32
 if s:d.text((540,y-14),s,font=S(40),anchor='mm',fill=(255,240,200),stroke_width=4,stroke_fill=(20,20,20,235))
 if k>8:
  d.text((540,1012),'고운사',font=B(42),anchor='mm',fill=(255,235,170),stroke_width=5,stroke_fill=(20,20,20,235));d.polygon([(526,1044),(554,1044),(540,1072)],fill=(255,235,170),outline=(20,20,20))
 d.multiline_text((540,1450),CR,font=S(25),anchor='mm',align='center',spacing=8,fill='white',stroke_width=3,stroke_fill=(20,20,20,220))
 i.save(f'cap{k}.png')
