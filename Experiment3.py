
import cv2
import numpy as np

img = cv2.imread('Images/cat.jpg')

if img is None:
    raise FileNotFoundError('Input image not found')

h, w = img.shape[:2]

print('Original size:', w, 'x', h)

small = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)

big_nearest = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST)

big_linear = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR)

big_cubic = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

print('Reduced size:', small.shape[1], 'x', small.shape[0])

print('Enlarged size:', big_cubic.shape[1], 'x', big_cubic.shape[0])

y, x, s = 230, 330, 200

crops = [b[y:y + s, x:x + s].copy() for b in (big_nearest, big_linear, big_cubic)]

for c, name in zip(crops, ['NEAREST', 'LINEAR', 'CUBIC']):
    cv2.putText(c, name, (5, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

compare = np.hstack(crops)

cv2.imshow('Original Image', img)

cv2.imshow('Reduced 0.5x (INTER_AREA)', small)

cv2.imshow('Enlarged 2x (INTER_CUBIC)', big_cubic)

cv2.imshow('Zoomed comparison of enlargement methods', compare)

cv2.waitKey(0)

cv2.destroyAllWindows()
