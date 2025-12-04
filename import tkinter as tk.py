import tkinter as tk

class CalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Kalkulator GUI")
        self.root.geometry("300x400")

        self.expression = ""
        self.input_text = tk.StringVar()

        # Entry display
        input_frame = tk.Frame(self.root, bd=2, relief="ridge")
        input_frame.pack(side="top", fill="both")

        input_field = tk.Entry(
            input_frame, textvariable=self.input_text,
            font=("Arial", 18), bd=5, relief="groove", justify="right"
        )
        input_field.pack(fill="both", ipadx=8, ipady=15)

        # Tombol
        btns_frame = tk.Frame(self.root)
        btns_frame.pack()

        buttons = [
            ("7","8","9","/"),
            ("4","5","6","*"),
            ("1","2","3","-"),
            ("C","0","=","+"),
        ]

        for row in buttons:
            row_frame = tk.Frame(btns_frame)
            row_frame.pack(fill="both", expand=True)
            for btn in row:
                button = tk.Button(
                    row_frame, text=btn, font=("Arial", 16),
                    width=5, height=2,
                    command=lambda b=btn: self.button_click(b)
                )
                button.pack(side="left", fill="both", expand=True)

    def button_click(self, value):
        if value == "C":
            self.expression = ""
            self.input_text.set("")
        elif value == "=":
            try:
                result = str(eval(self.expression))
                self.input_text.set(result)
                self.expression = result
            except:
                self.input_text.set("Error")
                self.expression = ""
        else:
            self.expression += value
            self.input_text.set(self.expression)


# Main program
root = tk.Tk()
calc = CalculatorGUI(root)
root.mainloop()
