#The rook tour starts at a1#
board = []
for row in range(8):
    board.append([0] * 8)


def can_visit(row, column):
    if 0 <= row < 8 and 0 <= column < 8:
        return board[row][column] == 0
    return False


row = 0
column = 0
visit = 1

while True:
    board[row][column] = visit

    # Try one square right, left, up, then down.
    if can_visit(row, column + 1):
        column += 1
    elif can_visit(row, column - 1):
        column -= 1
    elif can_visit(row + 1, column):
        row += 1
    elif can_visit(row - 1, column):
        row -= 1
    else:
        break

    visit += 1

# Show the board with a1 at the bottom left.
print("Rook tour - each number shows the order of visits")
for row in range(7, -1, -1):
    print(row + 1, *board[row], sep="\t")
print("\ta\tb\tc\td\te\tf\tg\th")
print("Squares visited:", visit)
print("Moves made:", visit - 1)
