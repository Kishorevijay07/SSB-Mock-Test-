import fitz
from PIL import Image,ImageDraw
pdf=fitz.open(r'C:\Users\KISHORE SELVARAJ\Downloads\All in ONE OIR faujibhaiya .pdf')
for group in range(0,819,50):
 out=Image.new('RGB',(1500,2200),'white'); draw=ImageDraw.Draw(out)
 for i in range(group,min(group+50,len(pdf))):
  pix=pdf[i].get_pixmap(matrix=fitz.Matrix(.25,.25),alpha=False)
  pic=Image.frombytes('RGB',(pix.width,pix.height),pix.samples); pic.thumbnail((145,205))
  x=((i-group)%10)*150; y=((i-group)//10)*440
  out.paste(pic,(x,y+20)); draw.text((x,y),str(i+1),fill='red')
 out.crop((0,0,1500,2200)).save(f'ocr/contact-{group+1:03}.jpg')
