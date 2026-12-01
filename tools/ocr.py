import fitz, sys, pathlib, numpy as np
from rapidocr_onnxruntime import RapidOCR
pdf=fitz.open(r'C:\Users\KISHORE SELVARAJ\Downloads\All in ONE OIR faujibhaiya .pdf')
engine=RapidOCR(intra_op_num_threads=2, inter_op_num_threads=1)
for p in map(int,sys.argv[1:]):
 path=pathlib.Path(f'ocr/page-{p:03}.txt')
 if path.exists(): continue
 page=pdf[p-1]; pix=page.get_pixmap(matrix=fitz.Matrix(1.6,1.6),alpha=False)
 im=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width,pix.n)
 result,_=engine(im)
 path.write_text('\n'.join(x[1] for x in result or []),encoding='utf8')
 print('PAGE',p,flush=True)
