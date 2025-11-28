import cv2
import numpy as np
from preprocess import preprocess_image, extract_biggest_contour
from ocr import get_digit
from solver import solve

# 1. Load and preprocess
img, gray, thresh = preprocess_image("sudoku.jpg")
approx = extract_biggest_contour(thresh)

pts = approx.reshape(4, 2)
pts = pts[np.argsort(pts[:, 1])]   # sort y
top_pts = pts[:2]
bottom_pts = pts[2:]
top_pts = top_pts[np.argsort(top_pts[:, 0])]
bottom_pts = bottom_pts[np.argsort(bottom_pts[:, 0])]
ordered = np.array([top_pts[0], top_pts[1], bottom_pts[0], bottom_pts[1]], dtype="float32")

# Warp
side = 450
dst = np.array([[0, 0], [side, 0], [0, side], [side, side]], dtype="float32")
matrix = cv2.getPerspectiveTransform(ordered, dst)
warped = cv2.warpPerspective(gray, matrix, (side, side))

# Split into 81 cells
cells = []
board = []
cell_size = side // 9

for r in range(9):
    row = []
    for c in range(9):
        cell = warped[r*cell_size:(r+1)*cell_size, c*cell_size:(c+1)*cell_size]
        num = get_digit(cell)
        row.append(num)
    board.append(row)

print("\n🧩 Extracted Board:")
for row in board:
    print(row)

# Solve
solve(board)

print("\n✅ Solved Board:")
for row in board:
    print(row)

# Insert solved digits back on warped image
solution_img = warped.copy()
for r in range(9):
    for c in range(9):
        cv2.putText(
            solution_img, str(board[r][c]),
            (c*cell_size + 10, r*cell_size + 40),
            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 0, 0), 2
        )

# Undo warp (reverse transform)
inv_matrix = cv2.getPerspectiveTransform(dst, ordered)
final_image = cv2.warpPerspective(solution_img, inv_matrix, (img.shape[1], img.shape[0]))

# Show final output
cv2.imshow("Solved Sudoku", final_image)
cv2.waitKey(0)