def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None, None

def is_valid(board, num, pos):
    row, col = pos

    # Check row
    for c in range(9):
        if board[row][c] == num:
            return False
    
    # Check column
    for r in range(9):
        if board[r][col] == num:
            return False

    # Check box
    box_r = row // 3
    box_c = col // 3

    for r in range(box_r * 3, box_r * 3 + 3):
        for c in range(box_c * 3, box_c * 3 + 3):
            if board[r][c] == num:
                return False

    return True

def solve(board):
    row, col = find_empty(board)

    if row is None:   # No empty space → solved!
        return True

    for num in range(1, 10):  
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve(board):
                return True
        
        board[row][col] = 0  # backtrack

    return False