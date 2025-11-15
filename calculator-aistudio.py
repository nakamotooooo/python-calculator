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
        
        # Create display frame
        # FIX: Added padx=0, pady=0 to remove margin around the screen
        display_frame = tk.Frame(root, bg='#2b2b2b')
        display_frame.pack(fill='both', padx=0, pady=0)
        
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
        
        # Create buttons frame
        # FIX: Added padx=0, pady=0 to remove margin around the button grid
        buttons_frame = tk.Frame(root, bg='#2b2b2b')
        buttons_frame.pack(fill='both', expand=True, padx=0, pady=0)
        
        # Configure grid to make buttons same size
        for i in range(4):
            buttons_frame.grid_columnconfigure(i, weight=1, uniform='button')
        for i in range(5):
            buttons_frame.grid_rowconfigure(i, weight=1, uniform='button')
        
        # Button layout - A dictionary is used for more flexible options (rowspan, columnspan)
        # FIX: The button layout is completely rearranged to meet your requirements.
        buttons = [
            # text, row, col, options_dict
            ('C', 0, 0, {'columnspan': 2}),  # C spans 2 columns
            ('/', 0, 2, {}), 
            ('*', 0, 3, {}),
            
            ('7', 1, 0, {}), 
            ('8', 1, 1, {}), 
            ('9', 1, 2, {}), 
            ('-', 1, 3, {}),
            
            ('4', 2, 0, {}), 
            ('5', 2, 1, {}), 
            ('6', 2, 2, {}), 
            ('+', 2, 3, {}),
            
            ('1', 3, 0, {}), 
            ('2', 3, 1, {}), 
            ('3', 3, 2, {}), 
            ('=', 3, 3, {'rowspan': 2}),  # = spans 2 rows
            
            ('0', 4, 0, {'columnspan': 2}), 
            ('.', 4, 2, {}),  # . is now next to 0
        ]
        
        for btn_info in buttons:
            text, row, col, options = btn_info
            
            # Determine button color and font
            if text in '+-*/=':
                bg_color = '#ff8c00'  # Dark orange for operators
                fg_color = 'white'
                btn_font = ('Arial', 24, 'bold')
            elif text in '0123456789.':
                bg_color = '#4a4a4a'  # Dark gray for operands
                fg_color = 'white'
                btn_font = ('Arial', 16)
            else: # 'C' button
                bg_color = '#666666'  # Medium gray for other buttons
                fg_color = 'white'
                btn_font = ('Arial', 16)
            
            button = tk.Button(buttons_frame, text=text, 
                             bg=bg_color, fg=fg_color, 
                             font=btn_font,
                             command=lambda t=text: self.on_button_click(t))
            
            # Use dictionary unpacking to apply grid options like rowspan and columnspan
            button.grid(row=row, column=col, sticky='nsew', padx=1, pady=1, **options)
    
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
            # Prevent multiple decimals in operand1
            if char == '.' and '.' in self.operand1:
                return
            self.operand1 += char
            self.display2.config(text=self.operand1)
        else:
            # Prevent multiple decimals in operand2
            if char == '.' and '.' in self.operand2:
                return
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
                    # Format result nicely
                    if result == int(result):
                        result = int(result)
                    else:
                        result = round(result, 8)
                
                self.display1.config(text=f"{self.operand1} {self.operator} {self.operand2} =")
                self.display2.config(text=str(result))
                
                # Set operand1 to the result for chained calculations
                self.operand1 = str(result) if result != "Error" else ""
                self.operator = ""
                self.operand2 = ""
            except ValueError:
                self.display2.config(text="Error")
                self.clear() # Clear state on error
    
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