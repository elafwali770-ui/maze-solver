import cv2
import numpy as np

walls = cv2.imread("walls.png", cv2.IMREAD_GRAYSCALE)

# شق ف حيط

broken = walls.copy()
broken[:60, 200:204] = 0

kernel = np.ones((5, 5), np.uint8)

# تصحيح الشق
closed = cv2.morphologyEx(broken, cv2.MORPH_CLOSE, kernel)

#زدت سمك الطريق لمسافه امان بين الطريق والحيوط

thick = cv2.dilate(closed, kernel)

cv2.imshow("broken", broken)
cv2.imshow("closed", closed)
cv2.imshow("thick", thick)
cv2.waitKey(0)