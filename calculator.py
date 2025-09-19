import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Calculator")
        self.root.geometry("340x480")
        self.root.configure(bg="#222831")
        self.expression = ""
        self.input_text = tk.StringVar()

        input_frame = tk.Frame(self.root, width=312, height=60, bd=0, bg="#393e46")
        input_frame.pack(side=tk.TOP, pady=20)

        input_field = tk.Entry(input_frame, font=('Segoe UI', 24, 'bold'), textvariable=self.input_text, width=15, bg="#eeeeee", fg="#222831", bd=0, justify=tk.RIGHT, relief=tk.FLAT)
        input_field.grid(row=0, column=0)
        input_field.pack(ipady=15)

        btns_frame = tk.Frame(self.root, width=312, height=272.5, bg="#222831")
        btns_frame.pack()

        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
            ('C', 5, 0)
        ]

        btn_style = {
            'font': ('Segoe UI', 16, 'bold'),
            'bd': 0,
            'width': 6,
            'height': 2,
            'bg': '#393e46',
            'fg': '#eeeeee',
            'activebackground': '#00adb5',
            'activeforeground': '#222831',
            'cursor': 'hand2',
        }

        for (text, row, col) in buttons:
            style = btn_style.copy()
            cmd = None
            if text == '=':
                style['bg'] = "#00adb5"
                style['fg'] = "#222831"
                cmd = self.evaluate
            elif text == 'C':
                style['bg'] = "#ff5722"
                style['fg'] = "#fff"
                style['width'] = 28
                cmd = self.clear
            elif text in ['+', '-', '*', '/']:
                style['bg'] = "#222831"
                style['fg'] = "#00adb5"
                cmd = lambda t=text: self.button_click(t)
            else:
                cmd = lambda t=text: self.button_click(t)
            btn = tk.Button(btns_frame, text=text, command=cmd, **style)
            if text == 'C':
                btn.grid(row=row, column=col, columnspan=4, padx=1, pady=8)
            else:
                btn.grid(row=row, column=col, padx=1, pady=8)

    def button_click(self, item):
        self.expression += str(item)
        self.input_text.set(self.expression)

    def clear(self):
        self.expression = ""
        self.input_text.set("")

    def evaluate(self):
        try:
            result = str(eval(self.expression))
            self.input_text.set(result)
            self.expression = result
        except Exception:
            self.input_text.set("Error")
            self.expression = ""

if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()
