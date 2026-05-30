import tkinter as tk

class TkinterWindow:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title('Tkinter Window')
        self.window.geometry('500x400')
        self.create_widgets()

    def create_widgets(self):
        # Label
        label = tk.Label(self.window, text='This is a label')
        label.pack()

        # Button
        button = tk.Button(self.window, text='Click me', command=lambda: print('Button clicked'))
        button.pack()

        # Entry
        entry = tk.Entry(self.window)
        entry.pack()

        # Frame
        frame = tk.Frame(self.window, bg='gray', width=200, height=50)
        frame.pack()

        # Text box
        text_box = tk.Text(self.window, height=10, width=40)
        text_box.pack()

    def run(self):
        self.window.mainloop()

if __name__ == '__main__':
    window = TkinterWindow()
    window.run()
