import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('Images/astronaut.jpg')

if img is None:
    raise FileNotFoundError('Input image not found')

b, g, r = cv2.split(img)

fig, ax = plt.subplots(2, 2, figsize=(11, 7))

ax[0, 0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
ax[0, 0].set_title('Input Image')
ax[0, 0].axis('off')

for ch, col, a in [
    (r, 'red', ax[0, 1]),
    (g, 'green', ax[1, 0]),
    (b, 'blue', ax[1, 1])
]:
    hist = cv2.calcHist([ch], [0], None, [256], [0, 256])
    a.plot(hist, color=col)
    a.fill_between(range(256), hist.ravel(), color=col, alpha=0.3)
    a.set_title(f'{col.capitalize()} channel histogram')
    a.set_xlim([0, 256])
    a.set_xlabel('Intensity')
    a.set_ylabel('Pixels')

    print(f'{col:>5}: mean = {ch.mean():6.2f}, std = {ch.std():6.2f}')

plt.tight_layout()
plt.show()
