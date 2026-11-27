import tkinter as tk

class MyApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.monitor = 0
        self.label = tk.Label(self, text="Hi")
        self.chessboard = ChessBoard(self)
        self.button = tk.Button(self, text="Press me", command=self.do_something)

        self.label.pack()
        self.chessboard.pack()
        self.button.pack()

    def do_something(self):
        self.label['text'] = "BOO"
        self.label['bg'] = "Blue"

    def increase_button_counter(self):
        self.monitor += 1
        self.label['text'] = f'{self.monitor} counters'

    def decrease_button_counter(self):
        self.monitor -= 1
        if self.monitor > 0:
            self.label['text'] = f'{self.monitor} counters, {self.chessboard.button_dict[(4,4)].counter}'
        else:
            self.label['text'] = f'No counters'


class ChessBoard(tk.Frame):
    def __init__(self, master: MyApp):
        super().__init__(master)
        self.button_dict = {}
        self.master = master

        for i in range(8):
            for j in range(8):
                new_button = ChessButton(self)
                new_button['text'] = f'{i}, {j}'
                new_button['width'] = 4
                new_button['height'] = 2
                if (i + j) % 2 == 0:
                    new_button['bg'] = 'Black'
                    new_button['fg'] = 'White'
                else:
                    new_button['bg'] = 'White'
                    new_button['fg'] = 'Black'

                new_button['command'] = new_button.pressed

                self.button_dict[(i,j)] = new_button

                new_button.grid(row=i, column=j)

class ChessButton(tk.Button):
    def __init__(self, master: ChessBoard):
        super().__init__(master)

        self.master = master
        self.counter = None
        self.after_id = None

    def pressed(self):
        if not self.after_id:
            self.master.master.increase_button_counter()
            self.counter = 10
            self['text'] = f'{self.counter}'
            self.after_id = self.after(1000, self.countdown)

    def countdown(self):
        if self.counter:
            self.counter -= 1
            self['text'] = f'{self.counter}'
            self.after(1000, self.countdown)
        else:
            self.master.master.decrease_button_counter()
            self.counter = None
            self.after_id = None
            self['text'] = 'Restart'


root = MyApp()

root.mainloop()
