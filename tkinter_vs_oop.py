import tkinter as tk

class MyApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.label = tk.Label(self, text="Hi")
        self.chessboard = ChessBoard(self)
        self.button = tk.Button(self, text="Press me", command=self.do_something)

        self.label.pack()
        self.chessboard.pack()
        self.button.pack()

    def do_something(self):
        self.label['text'] = "BOO"
        self.label['bg'] = "Blue"

class ChessBoard(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.button_dict = {}

        for i in range(8):
            for j in range(8):
                new_button = ChessButton(self)
                new_button['text'] = f'{i}, {j}'
                if (i + j) % 2 == 0:
                    new_button['bg'] = 'Black'
                else:
                    new_button['bg'] = 'White'

                new_button['command'] = new_button.pressed

                self.button_dict[(i,j)] = new_button

                new_button.grid(row=i, column=j)

class ChessButton(tk.Button):
    def __init__(self, master):
        super().__init__(master)

        self.counter = 0

    def pressed(self):
        self.counter += 1
        self['text'] = f'{self.counter}'

root = MyApp()

root.mainloop()
