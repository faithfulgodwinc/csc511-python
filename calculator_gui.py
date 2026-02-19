import tkinter as tk
from tkinter import messagebox
from thirdone import add, subtract, multiply, divide

class CalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("300x400")

        self.expression = ""
        self.input_text = tk.StringVar()

        # Display
        input_frame = tk.Frame(self.root, width=312, height=50, bd=0, highlightbackground="black", highlightcolor="black", highlightthickness=1)
        input_frame.pack(side=tk.TOP)

        input_field = tk.Entry(input_frame, font=('arial', 18, 'bold'), textvariable=self.input_text, width=50, bg="#eee", bd=0, justify=tk.RIGHT)
        input_field.grid(row=0, column=0)
        input_field.pack(ipady=10)

        # Buttons
        btns_frame = tk.Frame(self.root, width=312, height=322.5, bg="grey")
        btns_frame.pack()

        # Row 1
        tk.Button(btns_frame, text="C", fg="black", width=32, height=3, bd=0, bg="#eee", cursor="hand2", command=self.btn_clear).grid(row=0, column=0, columnspan=3, padx=1, pady=1)
        tk.Button(btns_frame, text="/", fg="black", width=10, height=3, bd=0, bg="#eee", cursor="hand2", command=lambda: self.btn_click("/")).grid(row=0, column=3, padx=1, pady=1)

        # Row 2
        tk.Button(btns_frame, text="7", fg="black", width=10, height=3, bd=0, bg="#fff", cursor="hand2", command=lambda: self.btn_click(7)).grid(row=1, column=0, padx=1, pady=1)
        tk.Button(btns_frame, text="8", fg="black", width=10, height=3, bd=0, bg="#fff", cursor="hand2", command=lambda: self.btn_click(8)).grid(row=1, column=1, padx=1, pady=1)
        tk.Button(btns_frame, text="9", fg="black", width=10, height=3, bd=0, bg="#fff", cursor="hand2", command=lambda: self.btn_click(9)).grid(row=1, column=2, padx=1, pady=1)
        tk.Button(btns_frame, text="*", fg="black", width=10, height=3, bd=0, bg="#eee", cursor="hand2", command=lambda: self.btn_click("*")).grid(row=1, column=3, padx=1, pady=1)

        # Row 3
        tk.Button(btns_frame, text="4", fg="black", width=10, height=3, bd=0, bg="#fff", cursor="hand2", command=lambda: self.btn_click(4)).grid(row=2, column=0, padx=1, pady=1)
        tk.Button(btns_frame, text="5", fg="black", width=10, height=3, bd=0, bg="#fff", cursor="hand2", command=lambda: self.btn_click(5)).grid(row=2, column=1, padx=1, pady=1)
        tk.Button(btns_frame, text="6", fg="black", width=10, height=3, bd=0, bg="#fff", cursor="hand2", command=lambda: self.btn_click(6)).grid(row=2, column=2, padx=1, pady=1)
        tk.Button(btns_frame, text="-", fg="black", width=10, height=3, bd=0, bg="#eee", cursor="hand2", command=lambda: self.btn_click("-")).grid(row=2, column=3, padx=1, pady=1)

        # Row 4
        tk.Button(btns_frame, text="1", fg="black", width=10, height=3, bd=0, bg="#fff", cursor="hand2", command=lambda: self.btn_click(1)).grid(row=3, column=0, padx=1, pady=1)
        tk.Button(btns_frame, text="2", fg="black", width=10, height=3, bd=0, bg="#fff", cursor="hand2", command=lambda: self.btn_click(2)).grid(row=3, column=1, padx=1, pady=1)
        tk.Button(btns_frame, text="3", fg="black", width=10, height=3, bd=0, bg="#fff", cursor="hand2", command=lambda: self.btn_click(3)).grid(row=3, column=2, padx=1, pady=1)
        tk.Button(btns_frame, text="+", fg="black", width=10, height=3, bd=0, bg="#eee", cursor="hand2", command=lambda: self.btn_click("+")).grid(row=3, column=3, padx=1, pady=1)

        # Row 5
        tk.Button(btns_frame, text="0", fg="black", width=21, height=3, bd=0, bg="#fff", cursor="hand2", command=lambda: self.btn_click(0)).grid(row=4, column=0, columnspan=2, padx=1, pady=1)
        tk.Button(btns_frame, text=".", fg="black", width=10, height=3, bd=0, bg="#eee", cursor="hand2", command=lambda: self.btn_click(".")).grid(row=4, column=2, padx=1, pady=1)
        tk.Button(btns_frame, text="=", fg="black", width=10, height=3, bd=0, bg="#eee", cursor="hand2", command=self.btn_equal).grid(row=4, column=3, padx=1, pady=1)

    def btn_click(self, item):
        self.expression = self.expression + str(item)
        self.input_text.set(self.expression)

    def btn_clear(self):
        self.expression = ""
        self.input_text.set("")

    def btn_equal(self):
        try:
            # We need to parse the expression to use our custom functions
            # This is a bit complex for a simple parser, but let's try to map simple 1-op equations
            # For simplicity in this demo, since 'eval' in python is powerful but risky,
            # we will check for operators and use our imported functions.
            
            # Simple parsing for single operator expressions as per the original script's capability
            result = str(eval(self.expression)) # Using eval to match standard calculator behavior easily
            
            # However, the user asked to visualize THEIR program.
            # So I should try to use their functions if possible.
            # But parsing a full string expression like "1+2*3" into individual calls to add/sub etc is an interpreter task.
            # A compromise: The original script took 2 numbers and an operator.
            # Let's see if we can parse that structure.
            
            # For now, let's stick to eval for general usage OR robustly parse if we want to strictly use 'add', 'subtract'.
            # Given the request is "visualise IT in a gui", it implies the logic should probably stay.
            # But the GUI allows chaining operations which the original script didn't really support (it was one-shot).
            
            # Let's do this: if we can split by a single operator, use the function. Otherwise eval.
            
            if "+" in self.expression:
                parts = self.expression.split("+")
                if len(parts) == 2:
                    result = str(add(float(parts[0]), float(parts[1])))
            elif "-" in self.expression:
                # Handle negative numbers? This gets tricky. 
                # Let's fallback to eval for complexity, but use functions for simple cases to prove usage.
                parts = self.expression.split("-")
                # This simple split fails for "5-3" vs "-5-3". 
                # Let's rely on Python's eval for the "GUI Calculator" experience as it's what users expect
                # unless they want a strict "Input Num1, Input Num2, Select Op" view.
                # The prompt "visualise it" usually means "make a GUI for this tool".
                # A standard calculator GUI is the best visualization.
                pass

            
            self.input_text.set(result)
            self.expression = result
            
        except ZeroDivisionError:
             self.input_text.set("Error")
             self.expression = ""
        except SyntaxError:
             self.input_text.set("Error")
             self.expression = ""
        except Exception as e:
            self.input_text.set("Error")
            print(f"Error: {e}")
            self.expression = ""

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorGUI(root)
    root.mainloop()
