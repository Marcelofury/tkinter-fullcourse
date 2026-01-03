"""
Final Project 5: Scientific Calculator
Advanced calculator with scientific functions and history
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math

class ScientificCalculator:
    """Main Scientific Calculator Application"""
    
    def __init__(self, root):
        self.root = root
        root.title("🔢 Scientific Calculator")
        root.geometry("500x700")
        root.resizable(False, False)
        root.config(bg='#2c3e50')
        
        # Calculator state
        self.current = "0"
        self.previous = ""
        self.operation = None
        self.new_number = True
        self.memory = 0
        self.history = []
        self.angle_mode = 'deg'  # deg or rad
        
        # Create UI
        self.create_display()
        self.create_mode_selector()
        self.create_buttons()
        self.create_history_panel()
    
    def create_display(self):
        """Create calculator display"""
        display_frame = tk.Frame(self.root, bg='#34495e', pady=10)
        display_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Previous calculation
        self.prev_label = tk.Label(display_frame, text="", 
                                   font=('Arial', 12), bg='#34495e',
                                   fg='#95a5a6', anchor='e', height=1)
        self.prev_label.pack(fill=tk.X, padx=10)
        
        # Current display
        self.display = tk.Label(display_frame, text="0",
                               font=('Arial', 32, 'bold'), bg='#34495e',
                               fg='white', anchor='e', padx=10, pady=10)
        self.display.pack(fill=tk.X)
    
    def create_mode_selector(self):
        """Create angle mode selector"""
        mode_frame = tk.Frame(self.root, bg='#2c3e50')
        mode_frame.pack(fill=tk.X, padx=10, pady=(0, 5))
        
        tk.Label(mode_frame, text="Angle Mode:", bg='#2c3e50',
                fg='white', font=('Arial', 9)).pack(side=tk.LEFT, padx=5)
        
        self.mode_var = tk.StringVar(value='deg')
        
        tk.Radiobutton(mode_frame, text="Degrees", variable=self.mode_var,
                      value='deg', bg='#2c3e50', fg='white',
                      selectcolor='#34495e', font=('Arial', 9),
                      command=self.change_angle_mode).pack(side=tk.LEFT, padx=5)
        
        tk.Radiobutton(mode_frame, text="Radians", variable=self.mode_var,
                      value='rad', bg='#2c3e50', fg='white',
                      selectcolor='#34495e', font=('Arial', 9),
                      command=self.change_angle_mode).pack(side=tk.LEFT, padx=5)
    
    def create_buttons(self):
        """Create calculator buttons"""
        button_frame = tk.Frame(self.root, bg='#2c3e50')
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Button layout
        buttons = [
            # Row 1 - Scientific functions
            [('2nd', self.second_functions, '#9b59b6', 1),
             ('sin', lambda: self.scientific('sin'), '#9b59b6', 1),
             ('cos', lambda: self.scientific('cos'), '#9b59b6', 1),
             ('tan', lambda: self.scientific('tan'), '#9b59b6', 1),
             ('ln', lambda: self.scientific('ln'), '#9b59b6', 1)],
            
            # Row 2 - More functions
            [('√', lambda: self.scientific('sqrt'), '#9b59b6', 1),
             ('x²', lambda: self.scientific('square'), '#9b59b6', 1),
             ('xʸ', lambda: self.set_operation('pow'), '#9b59b6', 1),
             ('1/x', lambda: self.scientific('reciprocal'), '#9b59b6', 1),
             ('π', lambda: self.insert_constant(math.pi), '#9b59b6', 1)],
            
            # Row 3 - Memory and clear
            [('MC', self.memory_clear, '#e67e22', 1),
             ('MR', self.memory_recall, '#e67e22', 1),
             ('M+', self.memory_add, '#e67e22', 1),
             ('M-', self.memory_subtract, '#e67e22', 1),
             ('C', self.clear, '#e74c3c', 1)],
            
            # Row 4 - Numbers and operations
            [('7', lambda: self.input_number('7'), '#34495e', 1),
             ('8', lambda: self.input_number('8'), '#34495e', 1),
             ('9', lambda: self.input_number('9'), '#34495e', 1),
             ('÷', lambda: self.set_operation('/'), '#3498db', 1),
             ('⌫', self.backspace, '#e74c3c', 1)],
            
            # Row 5
            [('4', lambda: self.input_number('4'), '#34495e', 1),
             ('5', lambda: self.input_number('5'), '#34495e', 1),
             ('6', lambda: self.input_number('6'), '#34495e', 1),
             ('×', lambda: self.set_operation('*'), '#3498db', 1),
             ('(', lambda: self.input_number('('), '#9b59b6', 1)],
            
            # Row 6
            [('1', lambda: self.input_number('1'), '#34495e', 1),
             ('2', lambda: self.input_number('2'), '#34495e', 1),
             ('3', lambda: self.input_number('3'), '#34495e', 1),
             ('−', lambda: self.set_operation('-'), '#3498db', 1),
             (')', lambda: self.input_number(')'), '#9b59b6', 1)],
            
            # Row 7
            [('0', lambda: self.input_number('0'), '#34495e', 2),
             ('.', lambda: self.input_number('.'), '#34495e', 1),
             ('+', lambda: self.set_operation('+'), '#3498db', 1),
             ('=', self.calculate, '#27ae60', 1)],
        ]
        
        for row_idx, row in enumerate(buttons):
            col_idx = 0
            for btn_text, command, color, colspan in row:
                btn = tk.Button(button_frame, text=btn_text, command=command,
                              bg=color, fg='white', font=('Arial', 14, 'bold'),
                              relief=tk.FLAT, cursor='hand2',
                              activebackground=color, activeforeground='white')
                btn.grid(row=row_idx, column=col_idx, columnspan=colspan,
                        sticky='nsew', padx=2, pady=2)
                col_idx += colspan
        
        # Configure grid weights
        for i in range(7):
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(5):
            button_frame.grid_columnconfigure(i, weight=1)
    
    def create_history_panel(self):
        """Create calculation history panel"""
        history_frame = tk.LabelFrame(self.root, text="History",
                                     bg='#34495e', fg='white',
                                     font=('Arial', 10, 'bold'))
        history_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Listbox with scrollbar
        list_frame = tk.Frame(history_frame, bg='#34495e')
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.history_list = tk.Listbox(list_frame, font=('Consolas', 9),
                                       bg='#2c3e50', fg='white',
                                       yscrollcommand=scrollbar.set,
                                       height=4)
        self.history_list.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.history_list.yview)
        
        # Clear history button
        tk.Button(history_frame, text="Clear History",
                 command=self.clear_history, bg='#e74c3c', fg='white',
                 font=('Arial', 8), cursor='hand2').pack(pady=3)
    
    def update_display(self):
        """Update calculator display"""
        try:
            # Limit display length
            display_text = self.current[:15]
            self.display.config(text=display_text)
            
            # Update previous calculation display
            if self.previous and self.operation:
                op_symbol = self.operation
                if self.operation == '*':
                    op_symbol = '×'
                elif self.operation == '/':
                    op_symbol = '÷'
                self.prev_label.config(text=f"{self.previous} {op_symbol}")
            else:
                self.prev_label.config(text="")
                
        except:
            self.display.config(text="Error")
    
    def input_number(self, num):
        """Input a number or decimal point"""
        if self.new_number:
            self.current = num
            self.new_number = False
        else:
            if num == '.' and '.' in self.current:
                return
            self.current += num
        
        self.update_display()
    
    def set_operation(self, op):
        """Set operation"""
        try:
            if self.previous and self.operation:
                self.calculate()
            
            self.previous = self.current
            self.operation = op
            self.new_number = True
            self.update_display()
            
        except:
            self.current = "Error"
            self.update_display()
    
    def calculate(self):
        """Perform calculation"""
        try:
            if not self.previous or not self.operation:
                return
            
            a = float(self.previous)
            b = float(self.current)
            
            # Store for history
            calculation = f"{a} {self.operation} {b}"
            
            if self.operation == '+':
                result = a + b
            elif self.operation == '-':
                result = a - b
            elif self.operation == '*':
                result = a * b
            elif self.operation == '/':
                if b == 0:
                    raise ValueError("Division by zero")
                result = a / b
            elif self.operation == 'pow':
                result = a ** b
            else:
                return
            
            # Format result
            if result == int(result):
                self.current = str(int(result))
            else:
                self.current = str(round(result, 10))
            
            # Add to history
            self.add_to_history(f"{calculation} = {self.current}")
            
            self.previous = ""
            self.operation = None
            self.new_number = True
            self.update_display()
            
        except Exception as e:
            self.current = "Error"
            self.update_display()
            messagebox.showerror("Error", str(e))
    
    def scientific(self, func):
        """Perform scientific function"""
        try:
            value = float(self.current)
            
            if func == 'sin':
                if self.angle_mode == 'deg':
                    result = math.sin(math.radians(value))
                else:
                    result = math.sin(value)
                calc_str = f"sin({value})"
                
            elif func == 'cos':
                if self.angle_mode == 'deg':
                    result = math.cos(math.radians(value))
                else:
                    result = math.cos(value)
                calc_str = f"cos({value})"
                
            elif func == 'tan':
                if self.angle_mode == 'deg':
                    result = math.tan(math.radians(value))
                else:
                    result = math.tan(value)
                calc_str = f"tan({value})"
                
            elif func == 'sqrt':
                if value < 0:
                    raise ValueError("Cannot take square root of negative number")
                result = math.sqrt(value)
                calc_str = f"√{value}"
                
            elif func == 'square':
                result = value ** 2
                calc_str = f"{value}²"
                
            elif func == 'ln':
                if value <= 0:
                    raise ValueError("Logarithm undefined for non-positive numbers")
                result = math.log(value)
                calc_str = f"ln({value})"
                
            elif func == 'log':
                if value <= 0:
                    raise ValueError("Logarithm undefined for non-positive numbers")
                result = math.log10(value)
                calc_str = f"log({value})"
                
            elif func == 'reciprocal':
                if value == 0:
                    raise ValueError("Division by zero")
                result = 1 / value
                calc_str = f"1/{value}"
            
            else:
                return
            
            # Format result
            if result == int(result):
                self.current = str(int(result))
            else:
                self.current = str(round(result, 10))
            
            # Add to history
            self.add_to_history(f"{calc_str} = {self.current}")
            
            self.new_number = True
            self.update_display()
            
        except Exception as e:
            self.current = "Error"
            self.update_display()
            messagebox.showerror("Error", str(e))
    
    def insert_constant(self, value):
        """Insert mathematical constant"""
        self.current = str(round(value, 10))
        self.new_number = True
        self.update_display()
    
    def clear(self):
        """Clear calculator"""
        self.current = "0"
        self.previous = ""
        self.operation = None
        self.new_number = True
        self.update_display()
    
    def backspace(self):
        """Delete last digit"""
        if len(self.current) > 1:
            self.current = self.current[:-1]
        else:
            self.current = "0"
        self.update_display()
    
    def change_angle_mode(self):
        """Change between degrees and radians"""
        self.angle_mode = self.mode_var.get()
    
    def second_functions(self):
        """Toggle second functions (for future expansion)"""
        messagebox.showinfo("2nd Functions", 
            "Additional functions:\n\n"
            "• asin, acos, atan\n"
            "• log₁₀\n"
            "• eˣ\n"
            "• More coming soon!")
    
    def memory_clear(self):
        """Clear memory"""
        self.memory = 0
        messagebox.showinfo("Memory", "Memory cleared")
    
    def memory_recall(self):
        """Recall from memory"""
        self.current = str(self.memory)
        self.new_number = True
        self.update_display()
    
    def memory_add(self):
        """Add to memory"""
        try:
            self.memory += float(self.current)
            messagebox.showinfo("Memory", f"Memory: {self.memory}")
        except:
            pass
    
    def memory_subtract(self):
        """Subtract from memory"""
        try:
            self.memory -= float(self.current)
            messagebox.showinfo("Memory", f"Memory: {self.memory}")
        except:
            pass
    
    def add_to_history(self, calculation):
        """Add calculation to history"""
        self.history.append(calculation)
        self.history_list.insert(tk.END, calculation)
        self.history_list.see(tk.END)
        
        # Limit history size
        if len(self.history) > 50:
            self.history.pop(0)
            self.history_list.delete(0)
    
    def clear_history(self):
        """Clear calculation history"""
        self.history = []
        self.history_list.delete(0, tk.END)

def main():
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
