import cv2
im=cv2.imread('ocr/key62.png',0)
for y in range(140,1650):
 count=(im[y,160:355]<125).sum()
 if count>105: print(y,count)
