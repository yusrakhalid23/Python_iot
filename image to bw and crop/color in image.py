import cv2

img = cv2.imread('rgb.png')

modified_img = img.copy()

for i in range(100):
    for j in range(100):
        modified_img[i, j] = 0

cv2.imshow('Modified Image', modified_img)
cv2.waitKey(0)
cv2.destroyAllWindows()