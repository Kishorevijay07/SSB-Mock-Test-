import cv2,numpy as np
im=cv2.imread('ocr/key62.png'); gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); e=cv2.Canny(gray,80,180); lines=cv2.HoughLinesP(e,1,np.pi/180,80,minLineLength=100,maxLineGap=20)
rows=[]
for z in lines[:,0]:
 x1,y1,x2,y2=z
 if abs(y2-y1)<9 and x1<360 and x2>300 and 140<y1<1600: rows.append((int((y1+y2)/2),int(x2-x1)))
print(sorted(rows))
