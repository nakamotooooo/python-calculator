import tkinter as tk
from tkinter import font

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.configure(bg='#2b2b2b')
        
        self.current = ""
        self.operand1 = ""
        self.operator = ""
        self.operand2 = ""
        
        # Create display frame with no padding
        display_frame = tk.Frame(root, bg='#2b2b2b')
        display_frame.pack(fill='both', expand=False, padx=0, pady=0)
        
        # First row - shows operand1 and operator
        self.display1 = tk.Label(display_frame, text="", anchor='e', 
                                 bg='#1a1a1a', fg='white', 
                                 font=('Arial', 16), padx=10, pady=5)
        self.display1.pack(fill='both', expand=True)
        
        # Second row - shows current input/result
        self.display2 = tk.Label(display_frame, text="0", anchor='e', 
                                 bg='#1a1a1a', fg='white', 
                                 font=('Arial', 20, 'bold'), padx=10, pady=5)
        self.display2.pack(fill='both', expand=True)
        
        # Create buttons frame with no padding
        buttons_frame = tk.Frame(root, bg='#2b2b2b')
        buttons_frame.pack(fill='both', expand=True, padx=0, pady=0)
        
        # Configure grid to make buttons same size
        for i in range(4):
            buttons_frame.grid_columnconfigure(i, weight=1, uniform='button')
        for i in range(5):
            buttons_frame.grid_rowconfigure(i, weight=1, uniform='button')
        
        # Button layout - C spans 2 columns, = spans 2 rows, 0 spans 2 columns
        buttons = [
            ('C', 0, 0, 1, 2),      # C spans 2 columns
            ('/', 0, 2, 1, 1),
            ('*', 0, 3, 1, 1),
            ('7', 1, 0, 1, 1),
            ('8', 1, 1, 1, 1),
            ('9', 1, 2, 1, 1),
            ('-', 1, 3, 1, 1),
            ('4', 2, 0, 1, 1),
            ('5', 2, 1, 1, 1),
            ('6', 2, 2, 1, 1),
            ('+', 2, 3, 1, 1),
            ('1', 3, 0, 1, 1),
            ('2', 3, 1, 1, 1),
            ('3', 3, 2, 1, 1),
            ('=', 3, 3, 2, 1),      # = spans 2 rows
            ('0', 4, 0, 1, 2),      # 0 spans 2 columns
            ('.', 4, 2, 1, 1),
        ]
        
        for btn in buttons:
            text = btn[0]
            row = btn[1]
            col = btn[2]
            rowspan = btn[3]
            colspan = btn[4]
            
            # Determine button color and font
            if text in '+-*/' or text == '=':
                bg_color = '#ff8c00'  # Dark orange for operators
                fg_color = 'white'
                btn_font = ('Arial', 24, 'bold')  # Big font for operators
            elif text in '0123456789.':
                bg_color = '#4a4a4a'  # Dark gray for operands
                fg_color = 'white'
                btn_font = ('Arial', 16)
            else:
                bg_color = '#666666'  # Medium gray for other buttons
                fg_color = 'white'
                btn_font = ('Arial', 16)
            
            button = tk.Button(buttons_frame, text=text, 
                             bg=bg_color, fg=fg_color, 
                             font=btn_font, borderwidth=1, relief='raised',
                             command=lambda t=text: self.on_button_click(t))
            button.grid(row=row, column=col, rowspan=rowspan, columnspan=colspan, 
                       sticky='nsew', padx=1, pady=1)
    
    def on_button_click(self, char):
        if char == 'C':
            self.clear()
        elif char == '=':
            self.calculate()
        elif char in '+-*/':
            self.set_operator(char)
        else:
            self.append_digit(char)
    
    def append_digit(self, char):
        if self.operator == "":
            self.operand1 += char
            self.display2.config(text=self.operand1)
        else:
            self.operand2 += char
            self.display2.config(text=self.operand2)
    
    def set_operator(self, op):
        if self.operand1 and not self.operand2:
            self.operator = op
            self.display1.config(text=f"{self.operand1} {self.operator}")
            self.display2.config(text="0")
    
    def calculate(self):
        if self.operand1 and self.operator and self.operand2:
            try:
                num1 = float(self.operand1)
                num2 = float(self.operand2)
                
                if self.operator == '+':
                    result = num1 + num2
                elif self.operator == '-':
                    result = num1 - num2
                elif self.operator == '*':
                    result = num1 * num2
                elif self.operator == '/':
                    result = num1 / num2 if num2 != 0 else "Error"
                
                if result != "Error":
                    result = int(result) if result == int(result) else round(result, 8)
                
                self.display1.config(text=f"{self.operand1} {self.operator} {self.operand2} =")
                self.display2.config(text=str(result))
                
                # Reset for next calculation
                self.operand1 = str(result) if result != "Error" else ""
                self.operator = ""
                self.operand2 = ""
            except:
                self.display2.config(text="Error")
    
    def clear(self):
        self.operand1 = ""
        self.operator = ""
        self.operand2 = ""
        self.display1.config(text="")
        self.display2.config(text="0")

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("350x450")
    root.minsize(300, 400)
    calculator = Calculator(root)
    root.mainloop()