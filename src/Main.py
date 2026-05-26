from Sudoku import *
from Gui import *

sudoku = Sudoku()
sudoku.read()
sudoku.getTextBoard()

runGui(sudoku)