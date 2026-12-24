
import cv2

img = cv2.imread('Images/cat.jpg')

if img is None:
    raise FileNotFoundError('Input image not found')

h, w = img.shape[:2]

print(f'Original image size: {w} x {h} (W x H)')

rot_90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

rot_180 = cv2.rotate(img, cv2.ROTATE_180)

rot_270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

for name, out in [('90', rot_90),
                  ('180', rot_180),
                  ('270', rot_270)]:

    oh, ow = out.shape[:2]

    print(f'Rotated {name:>3} deg size: {ow} x {oh} (W x H)')

cv2.imshow('Original Image', img)

cv2.imshow('Rotated 90 deg Clockwise', rot_90)

cv2.imshow('Rotated 180 deg Clockwise', rot_180)

cv2.imshow('Rotated 270 deg Clockwise', rot_270)

cv2.waitKey(0)

cv2.destroyAllWindows()
