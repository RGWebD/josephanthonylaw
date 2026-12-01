from PIL import Image, ImageDraw, ImageFont
R='/workspace/lead9/site-src'; B=f'{R}/brand'
W,H=2000,1400; s=Image.new('RGB',(W,H),'#f6f0e1'); d=ImageDraw.Draw(s)
F=lambda n: ImageFont.truetype(f'{R}/fonts/src_PublicSans.ttf',n)
FD=lambda n: ImageFont.truetype(f'{R}/fonts/src_Fraunces.ttf',n)
d.text((80,60),'Attorney Joe Anthony · logo refresh',font=FD(64),fill='#0b1f19')
d.text((80,145),'His real nameplate logo, redrawn as clean vector. Same layout and letterforms (Trajan-style caps via Cinzel), now crisp at any size.',font=F(26),fill='#5b5a55')
def paste(path,x,y,w,bg=None):
    im=Image.open(path).convert('RGBA'); im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    if bg: d.rectangle((x-30,y-30,x+w+30,y+im.height+30),fill=bg)
    s.paste(im,(x,y),im); return im.height
d.text((80,215),'BEFORE · attorneyjoeanthony.com/images/logo.png (301×76 px)',font=F(22),fill='#8a6a27')
o=Image.open(f'{B}/_source-logo-original.png').convert('RGB').resize((860,217),Image.NEAREST); s.paste(o,(80,255))
d.text((1060,215),'AFTER · vector redraw (plaque, primary)',font=F(22),fill='#8a6a27')
paste(f'{B}/logo-plaque.png',1060,255,860)
d.text((80,540),'On banker green',font=F(22),fill='#8a6a27'); paste(f'{B}/logo-cream.png',110,600,800,bg='#123d30')
d.text((1060,540),'On paper',font=F(22),fill='#8a6a27'); paste(f'{B}/logo-ink.png',1090,600,800,bg='#fbf7ec')
d.text((80,830),'Monogram + favicons',font=F(22),fill='#8a6a27'); paste(f'{B}/mark.png',80,870,220)
x=330
for n in (180,48,32,16):
    im=Image.open(f'{B}/favicon-{n}.png').convert('RGBA'); s.paste(im,(x,870+ (180-n)//2),im); x+=n+40
d.text((80,1110),'One-colour',font=F(22),fill='#8a6a27'); paste(f'{B}/logo-onecolor-black.png',80,1150,420); paste(f'{B}/logo-onecolor-white.png',560,1150,420,bg='#1d1c1a')
cols=[('#0B1F19','Desk green'),('#123D30','Banker green'),('#1F6B4F','Lamp glass'),('#C9A24A','Brass'),('#E9CF8A','Brass light'),('#FDF3C0','Legal pad'),('#C8463D','Margin red'),('#1E3A8A','Ink blue'),('#F6F0E1','Cream')]
d.text((1060,830),'Palette',font=F(22),fill='#8a6a27')
for i,(c,n) in enumerate(cols):
    xx=1060+(i%3)*300; yy=870+(i//3)*120
    d.rounded_rectangle((xx,yy,xx+90,yy+90),12,fill=c,outline='#00000022'); d.text((xx+105,yy+18),n,font=F(22),fill='#1d1c1a'); d.text((xx+105,yy+50),c,font=F(20),fill='#5b5a55')
d.text((1060,1250),'Type: Cinzel (logo only) · Fraunces (headings) · Caveat (handwritten ink) · Public Sans (body)',font=F(22),fill='#1d1c1a')
s.save('/workspace/lead9/brand-sheet.png'); s.save(f'{B}/_brand-sheet.png'); print('ok')
