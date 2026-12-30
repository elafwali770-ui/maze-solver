import cv2

# نقرأ الصورة بالرمادي
img = cv2.imread("maze.jpg", cv2.IMREAD_GRAYSCALE)

# نطبع حجمها

print("size : ", img.shape)

# نعرضها
cv2.imshow("maze", img)
cv2.waitKey(0)