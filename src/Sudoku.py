import csv
class Sudoku:

    def __init__(self):
        self.board = [['' for _ in range(9)] for _ in range(9)]

    def autoPrint(func):
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            if type(result) == str:
                print(result)
            return result
        return wrapper

    @autoPrint
    def getTextBoard(self):
        text = ""
        linecount = 0
        for line in self.board:
            line = ['_' if _ == '' else _ for _ in line ]
            s =" ".join(line)
            count = 0
            s = ''.join('|' if ch == ' ' and (count := count + 1) % 3 == 0 else ch for ch in s)
            if linecount % 3 == 0 and linecount != 0:
                text += (("─"*5+"+")*3) + "\n"
            linecount += 1
            text += s + "\n"
        return text

    def read(self, filePath = "Games\\1.csv"):
        try:
            with open(filePath, mode='r', encoding='utf-8') as file:
                csv_reader = csv.reader(file)
                self.board = []
                for row in csv_reader:
                    self.board.append(row)
                if len(self.board) != 9 or any(len(row) != 9 for row in self.board):
                    self.board = [['' for _ in range(9)] for _ in range(9)]
                    raise ValueError("Invalid Sudoku board size")
        except FileNotFoundError:
            s = f"Error: File '{filePath}' not found."
            print(s)
            return s
        except Exception as e:
            s = f"An error occurred: {e}"
            print(s)
            return s
        return self.board
    
    def write(self, filePath = "Games\\0.csv"):
        try:
            with open(filePath, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerows(self.board)
        except Exception as e:
            s = f"An error occurred: {e}"
            print(s)
            return s

    def solve(self):

        def delInRow(row, num):
            for variant in row:
                if num in variant:
                    variant.remove(num)

        def delInColumn(variants, colIndex, num):
            for i in range(9):
                if num in variants[i][colIndex]:
                    variants[i][colIndex].remove(num)

        def delInBlock(variants, rowIndex, colIndex, num):
            rowStart = (rowIndex // 3) * 3
            colStart = (colIndex // 3) * 3
            for i in range(rowStart, rowStart + 3):
                for j in range(colStart, colStart + 3):
                    if num in variants[i][j]:
                        variants[i][j].remove(num)

        variants = [[[i for i in range(1, 10)] for _ in range(9)] for _ in range(9)]
        for i in range(9):
            for j in range(9):
                num = int(self.board[i][j]) if self.board[i][j] != '' else 0
                if num > 0:
                    variants[i][j] = []
                    delInRow(variants[i], num)
                    delInColumn(variants, j, num)
                    delInBlock(variants, i, j, num)

        hasChanged = True
        while hasChanged:
            hasChanged = False
            for i in range(9):
                for j in range(9):
                    if len(variants[i][j]) == 1:
                        num = variants[i][j][0]
                        self.board[i][j] = str(num)
                        variants[i][j] = []
                        delInRow(variants[i], num)
                        delInColumn(variants, j, num)
                        delInBlock(variants, i, j, num)
                        hasChanged = True

        return variants
    
    def check(self):
        required = set(str(i) for i in range(1, 10))

        for row in self.board:
            if set(row) != required:
                return False

        for j in range(9):
            column = [self.board[i][j] for i in range(9)]
            if set(column) != required:
                return False

        for startRow in range(0, 9, 3):
            for startCol in range(0, 9, 3):
                block = [self.board[i][j]
                         for i in range(startRow, startRow + 3)
                         for j in range(startCol, startCol + 3)]
                if set(block) != required:
                    return False

        return True

        