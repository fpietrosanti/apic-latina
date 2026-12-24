"""Immagine profilo per gruppo/community WhatsApp (e WeChat), 1024x1024. Contenuto dentro il cerchio centrale (WhatsApp ritaglia a cerchio)."""
from PIL import Image, ImageDraw, ImageFont
import pathlib
NOTO='/usr/share/fonts/opentype/noto/'
def font(n,s,i=2): return ImageFont.truetype(NOTO+n,s,index=i)
GREEN=(32,77,64); RED=(173,65,51); PAPER=(251,249,244); INK=(23,46,41)
S=1024; im=Image.new('RGB',(S,S),PAPER); d=ImageDraw.Draw(im)
r,w=118,46; x0=S//2-int(1.5*r); y0=255
for dx,col in ((0,GREEN),(r,RED)): d.arc([x0+dx,y0,x0+dx+2*r,y0+2*r],180,360,fill=col,width=w)
d.text((S//2,y0+r+92),'APIC',font=font('NotoSerifCJK-Bold.ttc',190),fill=INK,anchor='mm')
d.text((S//2,y0+r+250),'中意交流协会',font=font('NotoSansCJK-Bold.ttc',76),fill=GREEN,anchor='mm')
d.text((S//2,y0+r+345),'LATINA',font=font('NotoSansCJK-Bold.ttc',44),fill=RED,anchor='mm')
out=pathlib.Path(__file__).resolve().parents[1]/'materiali_social'/'avatar-whatsapp-apic.png'
im.save(out); print(out)
