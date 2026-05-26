import tkinter as tk
import re
from Exceptions import *

def runGui(sudoku):
    def openNumberWindow(sbtn, sudoku):
        def set_value(s, b, w):
            row = int(s.grid_info()['row'])
            col = int(s.grid_info()['column'])

            value = b.cget("text")

            s.config(text=value, bg="white")
            sudoku.board[row][col] = value

            w.destroy()

        sbtn.config(bg="lightgrey")
        win = tk.Toplevel(root)
        win.resizable(False, False)
        win.title("Choose number")
        win.protocol("WM_DELETE_WINDOW", lambda: (sbtn.config(bg="white"), win.destroy()))
        grid_frame = tk.Frame(win)
        grid_frame.pack(expand=True, fill="both")
        grid_frame.config(bg="grey")

        for i in range(3):
            grid_frame.rowconfigure(i, weight=1)
            grid_frame.columnconfigure(i, weight=1)

        for i in range(3):
            for j in range(3):
                num = i*3+1+j
                btn = tk.Button(grid_frame, text=str(num),font=("Arial", 24))
                btn.config(command=lambda s=sbtn, b=btn, w=win: set_value(s, b, w))
                btn.grid(row=i, column=j, sticky="nsew")

        width, height = 200, 200
        x, y = root.winfo_pointerx()-int(width/2), root.winfo_pointery()-int(height/2)-20
        win.geometry(f"{width}x{height}+{x}+{y}")
        win.update_idletasks()
        win.lift()
        win.transient(root)
        win.grab_set() 

    def openSaveWindow(buttonText):
        result = {"name": None}

        def enter():
            result["name"] = re.sub(r'[\\/:*?"<>|]', "", entry.get())
            win.destroy()

        win = tk.Toplevel()
        win.title("Save file")

        tk.Label(win, text="Enter file name:", font=("Arial", 24)).pack(padx=10, pady=5)

        entry = tk.Entry(win, font=("Arial", 24))
        entry.pack(padx=10, pady=5)
        entry.focus()

        tk.Button(win, text=buttonText, command=enter, font=("Arial", 24)).pack(pady=5)

        win.bind("<Return>", lambda e: enter())

        win.grab_set()
        win.focus_force()
        win.wait_window()

        if result["name"] in ["", None]:
            raise EmptyFileNameException("Error: Empty file name")
        return result["name"]
        

    def fillButtons(sudoku,buttons,enableAll = False, disableNumbers = False):
        for i in range(9):
            for j in range(9):
                b = buttons[i][j]
                b.config(text=sudoku.board[i][j])
                if enableAll:
                    b.config(state="normal")
                if(disableNumbers and sudoku.board[i][j] != ""):
                    b.config(state="disabled")

    def save(sudoku, status):
        name = ""
        try:
            name = openSaveWindow("Save")
        except EmptyFileNameException as e:
            status.config(text = e.message)
            return
        
        res = sudoku.write(f"Games\\{name}.csv")
        if type(res) == str:
            status.config(text = res)
            return
        status.config(text = "Sudoku saved")

    def load(sudoku, status):
        name = ""
        try:
            name = openSaveWindow("Load")
        except EmptyFileNameException as e:
            status.config(text = e.message)
            return
        
        res = sudoku.read(f"Games\\{name}.csv")
        if type(res) == str:
            status.config(text = res)
            return
        fillButtons(sudoku,buttons,True,True)
        status.config(text = "Sudoku loaded")

    def check(sudoku, status):
        if sudoku.check():
           status.config(text = "Sudoku solved correctly")
        else:
            status.config(text = "Sudoku not solved")

    def solve(sudoku,buttons):
        sudoku.solve()
        fillButtons(sudoku,buttons)

    def clear(sudoku, status):
        sudoku.board = [["" for _ in range(9)] for _ in range(9)]
        fillButtons(sudoku,buttons,True)
        status.config(text = "Sudoku cleared")
                

    root = tk.Tk()
    root.geometry("800x880")
    root.title("Sudoku")
    root.resizable(False, False)

    # Top area
    top_frame = tk.Frame(root,height=50)
    top_frame.pack_propagate(False)
    top_frame.pack(fill="x")
    btn1 = tk.Button(top_frame, text="Save", font=("Arial", 24), command=lambda: save(sudoku, bottom_label))
    btn2 = tk.Button(top_frame, text="Load", font=("Arial", 24), command=lambda: load(sudoku, bottom_label))
    btn3 = tk.Button(top_frame, text="Check", font=("Arial", 24), command=lambda: check(sudoku, bottom_label))
    btn4 = tk.Button(top_frame, text="Solve", font=("Arial", 24), command=lambda: solve(sudoku, buttons))
    btn5 = tk.Button(top_frame, text="Clear", font=("Arial", 24), command=lambda: clear(sudoku, bottom_label))
    btn1.pack(side="left", padx=25, pady=0)
    btn2.pack(side="left", padx=25, pady=0)
    btn3.pack(side="left", padx=25, pady=0)
    btn4.pack(side="left", padx=25, pady=0)
    btn5.pack(side="left", padx=25, pady=0)

    # Grid area
    grid_frame = tk.Frame(root)
    grid_frame.pack(expand=True, fill="both")
    grid_frame.config(bg="grey")

    for i in range(9):
        grid_frame.rowconfigure(i, weight=1)
        grid_frame.columnconfigure(i, weight=1)

    buttons = [[i for i in range(9)] for _ in range(9)]
    for i in range(9):
        for j in range(9):
            btn = tk.Button(grid_frame, text=f"{sudoku.board[i][j]}", font=("Arial", 24), bg="white",width=84)
            btn.config(command=lambda b=btn, s=sudoku: openNumberWindow(b, s))
            if(sudoku.board[i][j] != ""):
                btn.config(state="disabled")
            x = 0
            y = 0
            if (i+1)%3 == 0:
                y = (0,10)
            if (j+1)%3 == 0:
                x = (0,10)
            if i == 0:
                y = (10,0)
            if j == 0:
                x = (10,0)
            btn.grid(row=i, column=j, sticky="nsew",padx=x,pady=y)
            buttons[i][j]=btn

    # Bottom area
    bottom_label = tk.Label(root, text="Status bar", font=("Arial", 24))
    bottom_label.pack()

    root.mainloop()