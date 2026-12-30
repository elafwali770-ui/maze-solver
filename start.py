import cv2, numpy as np, random


# رسم متاهة: 1 = حيط، 0 = ممر
g = np.ones((25, 25), np.uint8)
g[1, 1] = 0
stack = [(1, 1)]
while stack:
    r, c = stack[-1]
    nb = [(r+a, c+b, a, b) for a, b in ((2,0), (-2,0), (0,2), (0,-2))
          if 0 < r+a < 24 and 0 < c+b < 24 and g[r+a, c+b]]
    if not nb:
        stack.pop()
        continue
    nr, nc, a, b = random.choice(nb)
    g[r+a//2, c+b//2] = 0
    g[nr, nc] = 0
    stack.append((nr, nc))
g[0, 1] = 0      # المدخل
g[24, 23] = 0    # المخرج

img = np.kron(1 - g, np.ones((25, 25), np.uint8)) * 255
img = cv2.copyMakeBorder(img, 20, 20, 20, 20,
                         cv2.BORDER_CONSTANT, value=255)
cv2.imwrite("maze.jpg", img)
print("OK")
