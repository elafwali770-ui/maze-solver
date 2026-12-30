import cv2
import numpy as np
from collections import deque

grid = np.load("grid.npy").tolist()
rows, cols = len(grid), len(grid[0])
start, goal = (12, 37), (612, 587)

queue = deque([start])       
parent = {start: None}        # كل خانة من وين جيناها

while queue:
    r, c = queue.popleft()
    if (r, c) == goal:
        break
    for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
        if (0 <= nr < rows and 0 <= nc < cols
                and grid[nr][nc] == 0 and (nr, nc) not in parent):
            parent[(nr, nc)] = (r, c)
            queue.append((nr, nc))

if goal not in parent:
    raise SystemExit("ما فيش طريق")

# نرجع من النهاية للبداية

path = []
node = goal
while node is not None:
    path.append(node)
    node = parent[node]

print("طول الطريق:", len(path) - 1)
print("خانات زرناها:", len(parent))

img = cv2.imread("maze.jpg")[20:645, 20:645].copy()
points = np.array([(c, r) for r, c in path], np.int32)
cv2.polylines(img, [points], False, (0, 0, 255), 3)

cv2.imwrite("solution.png", img)
cv2.imshow("solution", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
