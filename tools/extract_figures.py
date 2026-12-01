import fitz
pdf=fitz.open(r'C:\Users\KISHORE SELVARAJ\Downloads\All in ONE OIR faujibhaiya .pdf')
for page,name,box in [(19,'b06',(35,120,555,360)),(21,'b13',(35,105,555,325)),(29,'c02',(30,150,480,355)),(22,'b17',(35,20,555,310))]:
 pdf[page-1].get_pixmap(matrix=fitz.Matrix(2.2,2.2),clip=fitz.Rect(*box),alpha=False).save(f'public/oir/{name}.png')
