import cv2

img = cv2.imread("rgb_3.png",1)

A,B,C = cv2.split(img)

img[:, :, 0]=0

cv2.imshow('Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()