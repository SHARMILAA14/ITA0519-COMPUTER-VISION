
import cv2
import os

img = cv2.imread('Images/coffee.jpg')

if img is None:
    raise FileNotFoundError('Input image not found')

h, w = img.shape[:2]

print(f'Original size: {w} x {h} (W x H)')

rotated = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

rh, rw = rotated.shape[:2]

print(f'Rotated size: {rw} x {rh} (W x H)')

expected = (h, w)

print('Dimension check:', 'PASSED' if (rw, rh) == expected else 'FAILED')

cv2.imshow('Original Image', img)

cv2.imshow('Rotated 270 deg Clockwise', rotated)

os.makedirs('output', exist_ok=True)

cv2.imwrite('output/rotated_270.jpg', rotated)

print('Saved:', os.path.exists('output/rotated_270.jpg'))

cv2.waitKey(0)

cv2.destroyAllWindows()
