# Practical 9: Program for Queen Chess Board

class QueenChessBoard:
    def __init__(self, size):
        self.size = size
        self.columns = []

    def place_in_next_row(self, column):
        self.columns.append(column)

    def remove_in_current_row(self):
        return self.columns.pop()

    def is_this_column_safe_in_next_row(self, column):
        row = len(self.columns)
        for queen_row, queen_column in enumerate(self.columns):
            # Same column
            if column == queen_column:
                return False
            # Diagonal \
            if queen_column - queen_row == column - row:
                return False
            # Diagonal /
            if queen_column + queen_row == column + row:
                return False
        return True

    def display(self):
        for row in range(self.size):
            for column in range(self.size):
                if column == self.columns[row]:
                    print('Q', end='')
                else:
                    print('.', end='')
            print()
        print()

def solve_queen(size):
    board = QueenChessBoard(size)
    number_of_solutions = 0
    row = 0
    column = 0

    while True:
        while column < size:
            if board.is_this_column_safe_in_next_row(column):
                board.place_in_next_row(column)
                row += 1
                column = 0
                break
            else:
                column += 1

        # If no valid column found, backtrack
        if column == size:
            if row == 0:
                break
            prev_column = board.remove_in_current_row()
            row -= 1
            column = prev_column + 1
            continue

        # If solution found
        if row == size:
            board.display()
            number_of_solutions += 1
            prev_column = board.remove_in_current_row()
            row -= 1
            column = prev_column + 1

    print("Number of solutions:", number_of_solutions)

# Run program
n = int(input("Enter n: "))
solve_queen(n)
