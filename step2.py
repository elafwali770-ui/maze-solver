
import cv2


img = cv2.imread("maze.jpg", cv2.IMREAD_GRAYSCALE)

t, walls = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY_INV)

cv2.imwrite("walls.png", walls)

cv2.imshow("original", img)
cv2.imshow("walls", walls)
cv2.waitKey(0)
cv2.destroyAllWindows()

