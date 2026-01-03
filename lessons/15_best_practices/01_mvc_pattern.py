"""
Lesson 15.1: MVC Pattern
Model-View-Controller pattern for better application structure
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Callable
import json
from datetime import datetime

# =============================================================================
# EXAMPLE 1: Simple MVC - Todo List
# =============================================================================

# MODEL
class TodoModel:
    """Model: Manages data and business logic"""
    
    def __init__(self):
        self.tasks = []
        self.observers = []
    
    def add_observer(self, observer: Callable):
        """Subscribe to model changes"""
        self.observers.append(observer)
    
    def notify_observers(self):
        """Notify all observers of changes"""
        for observer in self.observers:
            observer()
    
    def add_task(self, title: str, priority: str = "Medium") -> bool:
        """Add new task"""
        if not title.strip():
            return False
        
        task = {
            'id': len(self.tasks) + 1,
            'title': title,
            'priority': priority,
            'completed': False,
            'created': datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        
        self.tasks.append(task)
        self.notify_observers()
        return True
    
    def remove_task(self, task_id: int) -> bool:
        """Remove task by ID"""
        for task in self.tasks:
            if task['id'] == task_id:
                self.tasks.remove(task)
                self.notify_observers()
                return True
        return False
    
    def toggle_task(self, task_id: int) -> bool:
        """Toggle task completion status"""
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] = not task['completed']
                self.notify_observers()
                return True
        return False
    
    def get_tasks(self, filter_type: str = "all") -> List[dict]:
        """Get tasks with optional filter"""
        if filter_type == "active":
            return [t for t in self.tasks if not t['completed']]
        elif filter_type == "completed":
            return [t for t in self.tasks if t['completed']]
        else:
            return self.tasks.copy()
    
    def get_stats(self) -> dict:
        """Get task statistics"""
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t['completed'])
        return {
            'total': total,
            'completed': completed,
            'active': total - completed,
            'completion_rate': (completed / total * 100) if total > 0 else 0
        }

# VIEW
class TodoView:
    """View: Handles UI presentation"""
    
    def __init__(self, root):
        self.root = root
        root.title("MVC Todo List")
        root.geometry("600x550")
        
        # Header
        header = tk.Frame(root, bg='#3498db', height=60)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(header, text="📝 MVC Todo List", font=('Arial', 18, 'bold'),
                bg='#3498db', fg='white').pack(pady=15)
        
        # Input frame
        input_frame = tk.Frame(root, bg='white', pady=10)
        input_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(input_frame, text="Task:", bg='white', 
                font=('Arial', 10)).grid(row=0, column=0, padx=5, sticky='w')
        
        self.task_entry = tk.Entry(input_frame, width=30, font=('Arial', 11))
        self.task_entry.grid(row=0, column=1, padx=5)
        
        tk.Label(input_frame, text="Priority:", bg='white',
                font=('Arial', 10)).grid(row=0, column=2, padx=5)
        
        self.priority_var = tk.StringVar(value="Medium")
        self.priority_combo = ttk.Combobox(input_frame, textvariable=self.priority_var,
                                          values=["High", "Medium", "Low"],
                                          state='readonly', width=10)
        self.priority_combo.grid(row=0, column=3, padx=5)
        
        self.add_button = tk.Button(input_frame, text="Add Task", bg='#27ae60',
                                    fg='white', font=('Arial', 10, 'bold'),
                                    cursor='hand2', width=12)
        self.add_button.grid(row=0, column=4, padx=5)
        
        # Filter frame
        filter_frame = tk.Frame(root, bg='white')
        filter_frame.pack(fill=tk.X, padx=20, pady=5)
        
        tk.Label(filter_frame, text="Filter:", bg='white',
                font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        
        self.filter_var = tk.StringVar(value="all")
        
        for text, value in [("All", "all"), ("Active", "active"), ("Completed", "completed")]:
            tk.Radiobutton(filter_frame, text=text, variable=self.filter_var,
                          value=value, bg='white', font=('Arial', 9)).pack(side=tk.LEFT, padx=5)
        
        # Task list frame
        list_frame = tk.Frame(root, bg='white')
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Task listbox
        self.task_listbox = tk.Listbox(list_frame, font=('Arial', 10),
                                       yscrollcommand=scrollbar.set,
                                       selectmode=tk.SINGLE, bg='#f8f9fa',
                                       relief=tk.FLAT, bd=0, highlightthickness=1)
        self.task_listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_listbox.yview)
        
        # Buttons frame
        btn_frame = tk.Frame(root, bg='white')
        btn_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.toggle_button = tk.Button(btn_frame, text="Toggle Complete",
                                       bg='#f39c12', fg='white',
                                       font=('Arial', 9, 'bold'), width=15)
        self.toggle_button.pack(side=tk.LEFT, padx=5)
        
        self.delete_button = tk.Button(btn_frame, text="Delete Task",
                                       bg='#e74c3c', fg='white',
                                       font=('Arial', 9, 'bold'), width=15)
        self.delete_button.pack(side=tk.LEFT, padx=5)
        
        # Stats label
        self.stats_label = tk.Label(root, text="", bg='white',
                                   font=('Arial', 10), pady=10)
        self.stats_label.pack(fill=tk.X, padx=20)
    
    def display_tasks(self, tasks: List[dict]):
        """Display tasks in listbox"""
        self.task_listbox.delete(0, tk.END)
        
        for task in tasks:
            status = "✓" if task['completed'] else "○"
            priority_icon = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}[task['priority']]
            
            display_text = f"{status} {priority_icon} {task['title']} ({task['created']})"
            
            self.task_listbox.insert(tk.END, display_text)
            
            if task['completed']:
                self.task_listbox.itemconfig(tk.END, fg='gray')
    
    def display_stats(self, stats: dict):
        """Display statistics"""
        self.stats_label.config(
            text=f"Total: {stats['total']} | Active: {stats['active']} | "
                 f"Completed: {stats['completed']} | "
                 f"Completion: {stats['completion_rate']:.1f}%"
        )
    
    def get_task_input(self) -> tuple:
        """Get input from entry fields"""
        return self.task_entry.get(), self.priority_var.get()
    
    def clear_task_input(self):
        """Clear entry field"""
        self.task_entry.delete(0, tk.END)
    
    def get_selected_task_index(self) -> int:
        """Get selected task index"""
        selection = self.task_listbox.curselection()
        return selection[0] if selection else -1
    
    def show_error(self, message: str):
        """Show error message"""
        messagebox.showerror("Error", message)
    
    def show_info(self, message: str):
        """Show info message"""
        messagebox.showinfo("Info", message)

# CONTROLLER
class TodoController:
    """Controller: Handles user input and coordinates Model-View"""
    
    def __init__(self, model: TodoModel, view: TodoView):
        self.model = model
        self.view = view
        
        # Subscribe to model changes
        self.model.add_observer(self.update_view)
        
        # Connect view events to controller methods
        self.view.add_button.config(command=self.add_task)
        self.view.toggle_button.config(command=self.toggle_task)
        self.view.delete_button.config(command=self.delete_task)
        self.view.task_entry.bind('<Return>', lambda e: self.add_task())
        self.view.filter_var.trace('w', lambda *args: self.update_view())
        
        # Initial view update
        self.update_view()
    
    def add_task(self):
        """Handle add task request"""
        title, priority = self.view.get_task_input()
        
        if self.model.add_task(title, priority):
            self.view.clear_task_input()
        else:
            self.view.show_error("Task title cannot be empty!")
    
    def toggle_task(self):
        """Handle toggle task request"""
        index = self.view.get_selected_task_index()
        
        if index == -1:
            self.view.show_error("Please select a task!")
            return
        
        filter_type = self.view.filter_var.get()
        tasks = self.model.get_tasks(filter_type)
        
        if index < len(tasks):
            task_id = tasks[index]['id']
            self.model.toggle_task(task_id)
    
    def delete_task(self):
        """Handle delete task request"""
        index = self.view.get_selected_task_index()
        
        if index == -1:
            self.view.show_error("Please select a task!")
            return
        
        filter_type = self.view.filter_var.get()
        tasks = self.model.get_tasks(filter_type)
        
        if index < len(tasks):
            task_id = tasks[index]['id']
            self.model.remove_task(task_id)
    
    def update_view(self):
        """Update view with current model data"""
        filter_type = self.view.filter_var.get()
        tasks = self.model.get_tasks(filter_type)
        self.view.display_tasks(tasks)
        
        stats = self.model.get_stats()
        self.view.display_stats(stats)

# =============================================================================
# EXAMPLE 2: MVC Calculator
# =============================================================================

class CalcModel:
    """Calculator Model"""
    
    def __init__(self):
        self.current = "0"
        self.previous = ""
        self.operation = None
        self.observers = []
    
    def add_observer(self, observer):
        self.observers.append(observer)
    
    def notify(self):
        for observer in self.observers:
            observer()
    
    def input_number(self, num: str):
        if self.current == "0":
            self.current = num
        else:
            self.current += num
        self.notify()
    
    def input_operation(self, op: str):
        if self.previous and self.operation:
            self.calculate()
        self.previous = self.current
        self.current = "0"
        self.operation = op
        self.notify()
    
    def calculate(self):
        if not self.previous or not self.operation:
            return
        
        try:
            a = float(self.previous)
            b = float(self.current)
            
            if self.operation == '+':
                result = a + b
            elif self.operation == '-':
                result = a - b
            elif self.operation == '*':
                result = a * b
            elif self.operation == '/':
                result = a / b if b != 0 else "Error"
            
            self.current = str(result)
            self.previous = ""
            self.operation = None
            self.notify()
            
        except Exception:
            self.current = "Error"
            self.notify()
    
    def clear(self):
        self.current = "0"
        self.previous = ""
        self.operation = None
        self.notify()

class CalcView:
    """Calculator View"""
    
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title("MVC Calculator")
        self.window.geometry("300x400")
        self.window.config(bg='#2c3e50')
        
        # Display
        self.display = tk.Label(self.window, text="0", font=('Arial', 24),
                               bg='white', anchor='e', padx=10, pady=20)
        self.display.pack(fill=tk.X, padx=10, pady=10)
        
        # Buttons
        self.buttons = {}
        button_frame = tk.Frame(self.window, bg='#2c3e50')
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        layout = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['C', '0', '=', '+']
        ]
        
        for i, row in enumerate(layout):
            for j, text in enumerate(row):
                btn = tk.Button(button_frame, text=text, font=('Arial', 16),
                              bg='#34495e', fg='white', relief=tk.RAISED,
                              cursor='hand2')
                btn.grid(row=i, column=j, sticky='nsew', padx=2, pady=2)
                self.buttons[text] = btn
        
        for i in range(4):
            button_frame.grid_rowconfigure(i, weight=1)
            button_frame.grid_columnconfigure(i, weight=1)
    
    def update_display(self, text: str):
        self.display.config(text=text)

class CalcController:
    """Calculator Controller"""
    
    def __init__(self, model, view):
        self.model = model
        self.view = view
        
        self.model.add_observer(self.update_display)
        
        # Connect buttons
        for num in '0123456789':
            self.view.buttons[num].config(
                command=lambda n=num: self.model.input_number(n))
        
        for op in '+-*/':
            self.view.buttons[op].config(
                command=lambda o=op: self.model.input_operation(o))
        
        self.view.buttons['='].config(command=self.model.calculate)
        self.view.buttons['C'].config(command=self.model.clear)
    
    def update_display(self):
        self.view.update_display(self.model.current)

# =============================================================================
# MAIN MENU
# =============================================================================

def main():
    root = tk.Tk()
    root.title("Lesson 15.1: MVC Pattern")
    root.geometry("500x300")
    root.config(bg='white')
    
    tk.Label(root, text="MVC Pattern Examples", font=('Arial', 20, 'bold'),
             bg='white').pack(pady=30)
    
    tk.Label(root, text="Model-View-Controller Architecture",
             font=('Arial', 11, 'italic'), bg='white', fg='gray').pack()
    
    # Example 1: Todo List
    def open_todo():
        model = TodoModel()
        view = TodoView(tk.Toplevel(root))
        controller = TodoController(model, view)
    
    # Example 2: Calculator
    def open_calc():
        model = CalcModel()
        view = CalcView(root)
        controller = CalcController(model, view)
    
    btn_frame = tk.Frame(root, bg='white')
    btn_frame.pack(pady=30)
    
    tk.Button(btn_frame, text="📝 Todo List (MVC)", command=open_todo,
             bg='#3498db', fg='white', font=('Arial', 12, 'bold'),
             width=25, pady=10, cursor='hand2').pack(pady=10)
    
    tk.Button(btn_frame, text="🔢 Calculator (MVC)", command=open_calc,
             bg='#9b59b6', fg='white', font=('Arial', 12, 'bold'),
             width=25, pady=10, cursor='hand2').pack(pady=10)
    
    tk.Label(root, text="MVC separates data (Model), UI (View), and logic (Controller)",
             bg='white', fg='gray', font=('Arial', 9)).pack(pady=10)
    
    root.mainloop()

if __name__ == "__main__":
    main()
