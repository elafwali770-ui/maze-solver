import cv2
import numpy as np

walls = cv2.imread("walls.png", cv2.IMREAD_GRAYSCALE)


kernel = np.ones((5, 5), np.uint8)
walls = cv2.morphologyEx(walls, cv2.MORPH_CLOSE, kernel)
walls = cv2.dilate(walls, kernel)

# قص الاطار الي برا المتاهة
walls = walls[20:645, 20:645]

# الشبكة: 1 = حيط ، 0 = ممر
grid = (walls > 0).astype(np.uint8)




start = (12, 37)   
goal = (612, 587)   



print("حجم الشبكة:", grid.shape)
print("البداية:", grid[start], "النهاية:", grid[goal])
np.save("grid.npy", grid)


# نعرض الشبكة ونقطة البداية والنهاية

view = cv2.cvtColor((1 - grid) * 255, cv2.COLOR_GRAY2BGR)
cv2.circle(view, (start[1], start[0]), 6, (0, 255, 0), -1)
cv2.circle(view, (goal[1], goal[0]), 6, (255, 0, 0), -1)
cv2.imshow("grid", view)
cv2.waitKey(0)
cv2.destroyAllWindows()

