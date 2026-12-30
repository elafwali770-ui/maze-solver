# Maze Solver from an Image

## Project Description

Maze Solver from an Image is a Python-based project that solves maze puzzles using image processing techniques and search algorithms.

The system takes an image of a maze, processes it, converts it into a binary grid, and finds a path from the start point to the exit using BFS.

## Project Objectives

- Read maze images.
- Convert images into grayscale and binary formats.
- Detect walls and open paths.
- Represent the maze as a digital grid.
- Find a path from start to end.
- Display the final solution.

## Technologies Used

- Python
- OpenCV
- NumPy


## Algorithms and Techniques

- Grayscale Conversion
- Thresholding
- Morphological Operations
- Breadth-First Search (BFS)

## How it works

- Grayscale: the image is read as one channel (0-255).
- Thresholding: pixels of 127 or less become walls (white).
- Morphology: closing fills small gaps, dilation thickens walls (5x5 kernel).
- Binary grid: 1 = wall, 0 = free. The outer border is cropped.
- BFS: explores level by level and traces the path back from the goal.

## Installation

Install Python, then install the required libraries:

    pip install opencv-python numpy

## How to run
Run these files in order from the project folder:

```bash
python3 step2.py
python3 step4.py
python3 step5.py
```

When an image window opens, press any key to continue.

   | File | Purpose | Output |
|---|---|---|
| start.py | Generates a test maze | maze.jpg |
| step1.py | Reads and shows the image | - |
| step2.py | Thresholding | walls.png |
| step3.py | Morphology demo | - |
| step4.py | Morphology and binary grid | grid.npy |
| step5.py | BFS search and drawing | solution.png |

## Screenshots

### Input maze
![Input maze](maze.jpg)

### After thresholding
![Walls](walls.png)

### Solution
![Solution](solution.png)

## Project Type

Course Project - Image Processing

## Author

 Elaf wali 
