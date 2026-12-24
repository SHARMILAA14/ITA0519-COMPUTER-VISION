
import cv2
import numpy as np
import os

img = cv2.imread("Images/astronaut.jpg")

if img is None:
    raise FileNotFoundError("Image not found")

original = img.copy()

roi = img[0:100, 0:100].copy()
img[200:300, 200:300] = roi

print("Pasted correctly:", np.array_equal(img[200:300, 200:300], roi))

marked = img.copy()
cv2.rectangle(marked, (0, 0), (100, 100), (0, 255, 0), 2)
cv2.rectangle(marked, (200, 200), (300, 300), (0, 0, 255), 2)

cv2.imshow("Original", original)
cv2.imshow("Selected ROI", roi)
cv2.imshow("Modified Image", marked)

os.makedirs("output", exist_ok=True)
cv2.imwrite("output/roi_pasted.jpg", img)

cv2.waitKey(0)
cv2.destroyAllWindows()
