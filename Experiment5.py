
import cv2
import os

img = cv2.imread('Images/astronaut.jpg')

if img is None:
    raise FileNotFoundError('Input image not found')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

print('Colour image shape:', img.shape)
print('Grayscale image shape:', gray.shape)

cv2.imshow('Original Colour Image', img)
cv2.imshow('Grayscale Image', gray)

out_dir = 'output'
os.makedirs(out_dir, exist_ok=True)

out_path = os.path.join(out_dir, 'astronaut_gray.png')

ok = cv2.imwrite(out_path, gray)

saved = cv2.imread(out_path, cv2.IMREAD_GRAYSCALE)

print('Saved to', out_path, ':', ok)
print('Saved image identical:', saved is not None and (saved == gray).all())

cv2.waitKey(0)
cv2.destroyAllWindows()
