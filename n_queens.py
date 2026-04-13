# Practical 3: Implement N-Queens using backtracking

class QueenChessBoard:
    def __init__(self, size):
        self.size = size
        self.columns = []  # stores column index of queen in each row

    # Place queen in next row
    def place_in_next_row(self, column):
        self.columns.append(column)

    # Remove queen from current row (backtrack)
    def remove_in_current_row(self):
        return self.columns.pop()

    # Check if column is safe
    def is_this_column_safe_in_next_row(self, column):
        row = len(self.columns)
        for queen_row, queen_column in enumerate(self.columns):
            # Same column
            if column == queen_column:
                return False
            # Diagonal check
            if abs(column - queen_column) == abs(row - queen_row):
                return False
        return True

    # Display board
    def display(self):
        for row in range(self.size):
            for column in range(self.size):
                if row < len(self.columns) and column == self.columns[row]:
                    print("Q", end=" ")
                else:
                    print(".", end=" ")
            print()
        print("\n")

def solve_queen(board):
    # If all queens placed
    if len(board.columns) == board.size:
        board.display()
        return True

    # Try each column
    for column in range(board.size):
        if board.is_this_column_safe_in_next_row(column):
            board.place_in_next_row(column)
            if solve_queen(board):
                return True
            board.remove_in_current_row()  # backtrack
    return False

# ================= RUN =================
if __name__ == "__main__":
    n = 10  # Change board size here
    board = QueenChessBoard(n)
    if not solve_queen(board):
        print("No solution found.")
