"""
Final Project 1: Advanced Todo List Application
A complete task management application with database, priorities, and categories
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import sqlite3
from datetime import datetime
import json

class TodoDatabase:
    """Database manager for todo tasks"""
    
    def __init__(self, db_name='todo_app.db'):
        self.db_name = db_name
        self.create_tables()
    
    def create_tables(self):
        """Create database tables"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                category TEXT,
                priority TEXT,
                due_date TEXT,
                completed INTEGER DEFAULT 0,
                created_at TEXT,
                completed_at TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                color TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_task(self, title, description='', category='General', 
                 priority='Medium', due_date=''):
        """Add new task"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute('''
            INSERT INTO tasks (title, description, category, priority, 
                             due_date, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (title, description, category, priority, due_date, created_at))
        
        task_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return task_id
    
    def get_tasks(self, filter_category=None, filter_status=None):
        """Get tasks with optional filters"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        query = 'SELECT * FROM tasks WHERE 1=1'
        params = []
        
        if filter_category and filter_category != 'All':
            query += ' AND category = ?'
            params.append(filter_category)
        
        if filter_status == 'active':
            query += ' AND completed = 0'
        elif filter_status == 'completed':
            query += ' AND completed = 1'
        
        query += ' ORDER BY completed ASC, priority DESC, created_at DESC'
        
        cursor.execute(query, params)
        tasks = cursor.fetchall()
        
        conn.close()
        return tasks
    
    def update_task(self, task_id, **kwargs):
        """Update task fields"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        updates = []
        values = []
        
        for key, value in kwargs.items():
            updates.append(f'{key} = ?')
            values.append(value)
        
        values.append(task_id)
        
        query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(query, values)
        
        conn.commit()
        conn.close()
    
    def toggle_complete(self, task_id):
        """Toggle task completion status"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT completed FROM tasks WHERE id = ?', (task_id,))
        current = cursor.fetchone()[0]
        
        new_status = 0 if current else 1
        completed_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S") if new_status else None
        
        cursor.execute('''
            UPDATE tasks SET completed = ?, completed_at = ? WHERE id = ?
        ''', (new_status, completed_at, task_id))
        
        conn.commit()
        conn.close()
    
    def delete_task(self, task_id):
        """Delete task"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        conn.commit()
        conn.close()
    
    def get_categories(self):
        """Get all categories"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT DISTINCT category FROM tasks')
        categories = [row[0] for row in cursor.fetchall()]
        conn.close()
        return categories
    
    def get_statistics(self):
        """Get task statistics"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM tasks')
        total = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM tasks WHERE completed = 1')
        completed = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM tasks WHERE completed = 0')
        active = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            'total': total,
            'completed': completed,
            'active': active,
            'completion_rate': (completed / total * 100) if total > 0 else 0
        }

class TodoApp:
    """Main Todo Application"""
    
    def __init__(self, root):
        self.root = root
        root.title("📝 Advanced Todo List")
        root.geometry("900x650")
        root.config(bg='#ecf0f1')
        
        self.db = TodoDatabase()
        
        # Header
        self.create_header()
        
        # Toolbar
        self.create_toolbar()
        
        # Main content
        self.create_main_content()
        
        # Status bar
        self.create_status_bar()
        
        # Load tasks
        self.refresh_tasks()
    
    def create_header(self):
        """Create application header"""
        header = tk.Frame(self.root, bg='#2c3e50', height=70)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(header, text="📝 Advanced Todo List",
                font=('Arial', 24, 'bold'), bg='#2c3e50',
                fg='white').pack(side=tk.LEFT, padx=20, pady=15)
        
        # Stats
        self.stats_label = tk.Label(header, text="", font=('Arial', 11),
                                    bg='#2c3e50', fg='#ecf0f1')
        self.stats_label.pack(side=tk.RIGHT, padx=20)
    
    def create_toolbar(self):
        """Create toolbar with filters and actions"""
        toolbar = tk.Frame(self.root, bg='white', height=60)
        toolbar.pack(fill=tk.X)
        toolbar.pack_propagate(False)
        
        # Add task button
        tk.Button(toolbar, text="➕ Add Task", command=self.add_task_dialog,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                 cursor='hand2', padx=15, pady=5).pack(side=tk.LEFT, padx=10, pady=10)
        
        # Filter by category
        tk.Label(toolbar, text="Category:", bg='white',
                font=('Arial', 9)).pack(side=tk.LEFT, padx=5)
        
        self.category_var = tk.StringVar(value='All')
        self.category_combo = ttk.Combobox(toolbar, textvariable=self.category_var,
                                          width=15, state='readonly')
        self.category_combo.pack(side=tk.LEFT, padx=5)
        self.category_combo.bind('<<ComboboxSelected>>', lambda e: self.refresh_tasks())
        
        # Filter by status
        tk.Label(toolbar, text="Status:", bg='white',
                font=('Arial', 9)).pack(side=tk.LEFT, padx=(20, 5))
        
        self.status_var = tk.StringVar(value='all')
        
        for text, value in [("All", "all"), ("Active", "active"), ("Completed", "completed")]:
            tk.Radiobutton(toolbar, text=text, variable=self.status_var,
                          value=value, bg='white', command=self.refresh_tasks).pack(
                          side=tk.LEFT, padx=3)
    
    def create_main_content(self):
        """Create main content area with task list"""
        content = tk.Frame(self.root, bg='#ecf0f1')
        content.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Task list with treeview
        columns = ('ID', 'Priority', 'Title', 'Category', 'Due Date', 'Status')
        
        self.tree = ttk.Treeview(content, columns=columns, show='headings',
                                selectmode='browse', height=15)
        
        # Column headings
        self.tree.heading('ID', text='ID')
        self.tree.heading('Priority', text='Priority')
        self.tree.heading('Title', text='Title')
        self.tree.heading('Category', text='Category')
        self.tree.heading('Due Date', text='Due Date')
        self.tree.heading('Status', text='Status')
        
        # Column widths
        self.tree.column('ID', width=50, anchor='center')
        self.tree.column('Priority', width=80, anchor='center')
        self.tree.column('Title', width=300, anchor='w')
        self.tree.column('Category', width=120, anchor='center')
        self.tree.column('Due Date', width=120, anchor='center')
        self.tree.column('Status', width=100, anchor='center')
        
        # Scrollbar
        scrollbar = tk.Scrollbar(content, command=self.tree.yview)
        self.tree.config(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Context menu
        self.tree.bind('<Double-1>', lambda e: self.view_task_details())
        self.tree.bind('<Button-3>', self.show_context_menu)
        
        # Action buttons
        btn_frame = tk.Frame(self.root, bg='#ecf0f1')
        btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        tk.Button(btn_frame, text="✓ Toggle Complete", command=self.toggle_complete,
                 bg='#3498db', fg='white', width=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="✏️ Edit", command=self.edit_task,
                 bg='#f39c12', fg='white', width=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="🗑️ Delete", command=self.delete_task,
                 bg='#e74c3c', fg='white', width=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="📊 Statistics", command=self.show_statistics,
                 bg='#9b59b6', fg='white', width=15).pack(side=tk.LEFT, padx=5)
    
    def create_status_bar(self):
        """Create status bar"""
        self.status_bar = tk.Label(self.root, text="Ready", bg='#34495e',
                                  fg='white', anchor='w', padx=10, pady=5,
                                  font=('Arial', 9))
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
    
    def refresh_tasks(self):
        """Refresh task list"""
        # Clear treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get filters
        category = self.category_var.get()
        status = self.status_var.get()
        
        # Get tasks
        tasks = self.db.get_tasks(
            filter_category=None if category == 'All' else category,
            filter_status=status
        )
        
        # Priority colors
        priority_colors = {
            'High': '#e74c3c',
            'Medium': '#f39c12',
            'Low': '#27ae60'
        }
        
        # Add to treeview
        for task in tasks:
            task_id, title, desc, cat, priority, due, completed, created, comp_at = task
            
            status_text = '✓ Completed' if completed else '○ Active'
            
            item = self.tree.insert('', tk.END, values=(
                task_id, priority, title, cat,
                due or 'No date', status_text
            ))
            
            # Color by priority
            if completed:
                self.tree.item(item, tags=('completed',))
            else:
                self.tree.item(item, tags=(priority.lower(),))
        
        # Configure tags
        self.tree.tag_configure('completed', foreground='gray')
        self.tree.tag_configure('high', foreground='#e74c3c')
        self.tree.tag_configure('medium', foreground='#f39c12')
        self.tree.tag_configure('low', foreground='#27ae60')
        
        # Update category list
        categories = ['All'] + self.db.get_categories()
        self.category_combo['values'] = categories
        
        # Update stats
        self.update_stats()
        self.status_bar.config(text=f"Showing {len(tasks)} tasks")
    
    def update_stats(self):
        """Update statistics"""
        stats = self.db.get_statistics()
        self.stats_label.config(
            text=f"Total: {stats['total']} | Active: {stats['active']} | "
                 f"Completed: {stats['completed']} | {stats['completion_rate']:.1f}% Complete"
        )
    
    def add_task_dialog(self):
        """Show add task dialog"""
        AddTaskDialog(self.root, self.db, self.refresh_tasks)
    
    def view_task_details(self):
        """View task details"""
        selection = self.tree.selection()
        if not selection:
            return
        
        task_id = self.tree.item(selection[0])['values'][0]
        TaskDetailsDialog(self.root, self.db, task_id, self.refresh_tasks)
    
    def edit_task(self):
        """Edit selected task"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a task to edit")
            return
        
        task_id = self.tree.item(selection[0])['values'][0]
        EditTaskDialog(self.root, self.db, task_id, self.refresh_tasks)
    
    def toggle_complete(self):
        """Toggle task completion"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a task")
            return
        
        task_id = self.tree.item(selection[0])['values'][0]
        self.db.toggle_complete(task_id)
        self.refresh_tasks()
    
    def delete_task(self):
        """Delete selected task"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a task to delete")
            return
        
        if messagebox.askyesno("Confirm Delete", "Delete this task?"):
            task_id = self.tree.item(selection[0])['values'][0]
            self.db.delete_task(task_id)
            self.refresh_tasks()
    
    def show_context_menu(self, event):
        """Show context menu on right-click"""
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label="View Details", command=self.view_task_details)
        menu.add_command(label="Edit", command=self.edit_task)
        menu.add_command(label="Toggle Complete", command=self.toggle_complete)
        menu.add_separator()
        menu.add_command(label="Delete", command=self.delete_task)
        menu.post(event.x_root, event.y_root)
    
    def show_statistics(self):
        """Show statistics window"""
        StatisticsWindow(self.root, self.db)

class AddTaskDialog:
    """Dialog for adding new task"""
    
    def __init__(self, parent, db, callback):
        self.db = db
        self.callback = callback
        
        self.window = tk.Toplevel(parent)
        self.window.title("Add New Task")
        self.window.geometry("400x400")
        self.window.config(bg='white')
        self.window.transient(parent)
        self.window.grab_set()
        
        # Form
        form = tk.Frame(self.window, bg='white')
        form.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        tk.Label(form, text="Title:*", bg='white',
                font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=5)
        self.title_entry = tk.Entry(form, width=30, font=('Arial', 10))
        self.title_entry.grid(row=0, column=1, pady=5, sticky='ew')
        
        # Description
        tk.Label(form, text="Description:", bg='white',
                font=('Arial', 10)).grid(row=1, column=0, sticky='nw', pady=5)
        self.desc_text = tk.Text(form, width=30, height=4, font=('Arial', 10))
        self.desc_text.grid(row=1, column=1, pady=5, sticky='ew')
        
        # Category
        tk.Label(form, text="Category:", bg='white',
                font=('Arial', 10)).grid(row=2, column=0, sticky='w', pady=5)
        self.category_var = tk.StringVar(value='General')
        categories = ['General', 'Work', 'Personal', 'Shopping', 'Health']
        ttk.Combobox(form, textvariable=self.category_var, values=categories,
                    width=27).grid(row=2, column=1, pady=5, sticky='ew')
        
        # Priority
        tk.Label(form, text="Priority:", bg='white',
                font=('Arial', 10)).grid(row=3, column=0, sticky='w', pady=5)
        self.priority_var = tk.StringVar(value='Medium')
        ttk.Combobox(form, textvariable=self.priority_var,
                    values=['High', 'Medium', 'Low'], state='readonly',
                    width=27).grid(row=3, column=1, pady=5, sticky='ew')
        
        # Due Date
        tk.Label(form, text="Due Date:", bg='white',
                font=('Arial', 10)).grid(row=4, column=0, sticky='w', pady=5)
        self.date_entry = tk.Entry(form, width=30, font=('Arial', 10))
        self.date_entry.insert(0, 'YYYY-MM-DD (optional)')
        self.date_entry.grid(row=4, column=1, pady=5, sticky='ew')
        
        form.columnconfigure(1, weight=1)
        
        # Buttons
        btn_frame = tk.Frame(self.window, bg='white')
        btn_frame.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        tk.Button(btn_frame, text="Add Task", command=self.add_task,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                 width=15, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Cancel", command=self.window.destroy,
                 bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'),
                 width=15, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        self.title_entry.focus()
    
    def add_task(self):
        """Add task to database"""
        title = self.title_entry.get().strip()
        
        if not title:
            messagebox.showerror("Error", "Title is required!")
            return
        
        description = self.desc_text.get('1.0', tk.END).strip()
        category = self.category_var.get()
        priority = self.priority_var.get()
        due_date = self.date_entry.get().strip()
        
        if due_date == 'YYYY-MM-DD (optional)':
            due_date = ''
        
        self.db.add_task(title, description, category, priority, due_date)
        self.callback()
        self.window.destroy()

class EditTaskDialog(AddTaskDialog):
    """Dialog for editing existing task"""
    
    def __init__(self, parent, db, task_id, callback):
        self.task_id = task_id
        super().__init__(parent, db, callback)
        
        self.window.title("Edit Task")
        
        # Load task data
        self.load_task()
    
    def load_task(self):
        """Load task data"""
        tasks = self.db.get_tasks()
        task = next((t for t in tasks if t[0] == self.task_id), None)
        
        if task:
            task_id, title, desc, cat, priority, due, completed, created, comp_at = task
            
            self.title_entry.delete(0, tk.END)
            self.title_entry.insert(0, title)
            
            self.desc_text.delete('1.0', tk.END)
            self.desc_text.insert('1.0', desc or '')
            
            self.category_var.set(cat)
            self.priority_var.set(priority)
            
            self.date_entry.delete(0, tk.END)
            self.date_entry.insert(0, due or '')
    
    def add_task(self):
        """Update task in database"""
        title = self.title_entry.get().strip()
        
        if not title:
            messagebox.showerror("Error", "Title is required!")
            return
        
        description = self.desc_text.get('1.0', tk.END).strip()
        category = self.category_var.get()
        priority = self.priority_var.get()
        due_date = self.date_entry.get().strip()
        
        self.db.update_task(self.task_id,
                          title=title,
                          description=description,
                          category=category,
                          priority=priority,
                          due_date=due_date)
        
        self.callback()
        self.window.destroy()

class TaskDetailsDialog:
    """Dialog showing task details"""
    
    def __init__(self, parent, db, task_id, callback):
        self.window = tk.Toplevel(parent)
        self.window.title("Task Details")
        self.window.geometry("450x400")
        self.window.config(bg='white')
        
        tasks = db.get_tasks()
        task = next((t for t in tasks if t[0] == task_id), None)
        
        if not task:
            self.window.destroy()
            return
        
        task_id, title, desc, cat, priority, due, completed, created, comp_at = task
        
        # Header
        header = tk.Frame(self.window, bg='#3498db', height=60)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(header, text="Task Details", font=('Arial', 16, 'bold'),
                bg='#3498db', fg='white').pack(pady=15)
        
        # Details
        details = tk.Frame(self.window, bg='white')
        details.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(details, text=f"Title: {title}", bg='white',
                font=('Arial', 12, 'bold'), anchor='w').pack(fill=tk.X, pady=5)
        
        if desc:
            tk.Label(details, text="Description:", bg='white',
                    font=('Arial', 10, 'bold')).pack(anchor='w', pady=(10, 0))
            tk.Label(details, text=desc, bg='white', font=('Arial', 10),
                    wraplength=400, justify=tk.LEFT).pack(anchor='w', pady=5)
        
        info = f"""
Category: {cat}
Priority: {priority}
Due Date: {due or 'Not set'}
Status: {'Completed' if completed else 'Active'}
Created: {created}
{f'Completed: {comp_at}' if comp_at else ''}
        """.strip()
        
        tk.Label(details, text=info, bg='#f8f9fa', font=('Arial', 10),
                justify=tk.LEFT, anchor='w', padx=10, pady=10).pack(fill=tk.X, pady=10)
        
        tk.Button(self.window, text="Close", command=self.window.destroy,
                 bg='#95a5a6', fg='white', width=15).pack(pady=10)

class StatisticsWindow:
    """Statistics window"""
    
    def __init__(self, parent, db):
        self.window = tk.Toplevel(parent)
        self.window.title("Statistics")
        self.window.geometry("500x400")
        self.window.config(bg='white')
        
        stats = db.get_statistics()
        
        tk.Label(self.window, text="📊 Task Statistics",
                font=('Arial', 18, 'bold'), bg='white').pack(pady=20)
        
        stats_frame = tk.Frame(self.window, bg='white')
        stats_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=20)
        
        info = f"""
Total Tasks: {stats['total']}
Active Tasks: {stats['active']}
Completed Tasks: {stats['completed']}
Completion Rate: {stats['completion_rate']:.1f}%
        """.strip()
        
        tk.Label(stats_frame, text=info, font=('Arial', 14),
                bg='#ecf0f1', justify=tk.LEFT, anchor='w',
                padx=20, pady=20).pack(fill=tk.BOTH, expand=True)

def main():
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
