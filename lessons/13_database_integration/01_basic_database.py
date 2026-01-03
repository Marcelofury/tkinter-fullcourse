"""
Lesson 13.1: Basic Database Operations
SQLite basics with Tkinter - Create, Read, Update, Delete
"""

import tkinter as tk
from tkinter import messagebox
import sqlite3
import os

# =============================================================================
# DATABASE SETUP
# =============================================================================

DB_FILE = 'students.db'

def init_database():
    """Initialize the database and create tables"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            grade TEXT,
            email TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

# =============================================================================
# EXAMPLE 1: Simple Insert Form
# =============================================================================

class InsertFormApp:
    """Simple form to insert records into database"""
    
    def __init__(self, root):
        self.root = root
        root.title("Example 1: Insert Data")
        root.geometry("400x300")
        
        tk.Label(root, text="Add New Student", font=('Arial', 14, 'bold')).pack(pady=20)
        
        # Form fields
        form_frame = tk.Frame(root)
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.name_entry = tk.Entry(form_frame, width=30)
        self.name_entry.grid(row=0, column=1, pady=5)
        
        tk.Label(form_frame, text="Age:").grid(row=1, column=0, sticky='e', padx=5, pady=5)
        self.age_entry = tk.Entry(form_frame, width=30)
        self.age_entry.grid(row=1, column=1, pady=5)
        
        tk.Label(form_frame, text="Grade:").grid(row=2, column=0, sticky='e', padx=5, pady=5)
        self.grade_entry = tk.Entry(form_frame, width=30)
        self.grade_entry.grid(row=2, column=1, pady=5)
        
        tk.Label(form_frame, text="Email:").grid(row=3, column=0, sticky='e', padx=5, pady=5)
        self.email_entry = tk.Entry(form_frame, width=30)
        self.email_entry.grid(row=3, column=1, pady=5)
        
        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="Add Student", command=self.add_student,
                 bg='#27ae60', fg='white', font=('Arial', 11, 'bold'), width=12).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Clear", command=self.clear_form,
                 bg='#95a5a6', fg='white', font=('Arial', 11, 'bold'), width=12).pack(side=tk.LEFT, padx=5)
        
        # Status label
        self.status = tk.Label(root, text="", font=('Arial', 9), fg='blue')
        self.status.pack()
    
    def add_student(self):
        """Add student to database"""
        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()
        grade = self.grade_entry.get().strip()
        email = self.email_entry.get().strip()
        
        if not name:
            messagebox.showwarning("Missing Data", "Please enter student name!")
            return
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            
            cursor.execute(
                "INSERT INTO students (name, age, grade, email) VALUES (?, ?, ?, ?)",
                (name, int(age) if age else None, grade, email)
            )
            
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Success", f"Student '{name}' added successfully!")
            self.clear_form()
            self.status.config(text=f"✅ Added: {name}", fg='green')
            
        except ValueError:
            messagebox.showerror("Invalid Data", "Age must be a number!")
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))
    
    def clear_form(self):
        """Clear all form fields"""
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.grade_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.name_entry.focus()

# =============================================================================
# EXAMPLE 2: Display All Records
# =============================================================================

class DisplayRecordsApp:
    """Display all database records"""
    
    def __init__(self, root):
        self.root = root
        root.title("Example 2: Display Records")
        root.geometry("600x400")
        
        tk.Label(root, text="All Students", font=('Arial', 14, 'bold')).pack(pady=15)
        
        # Text widget to display records
        text_frame = tk.Frame(root)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text_display = tk.Text(text_frame, yscrollcommand=scrollbar.set,
                                    font=('Courier', 10), wrap=tk.WORD)
        self.text_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text_display.yview)
        
        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Refresh", command=self.load_records,
                 bg='#3498db', fg='white', font=('Arial', 11, 'bold')).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Clear All Data", command=self.clear_all,
                 bg='#e74c3c', fg='white', font=('Arial', 11, 'bold')).pack(side=tk.LEFT, padx=5)
        
        # Load records on start
        self.load_records()
    
    def load_records(self):
        """Load and display all records"""
        self.text_display.delete(1.0, tk.END)
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM students ORDER BY name")
            rows = cursor.fetchall()
            
            if not rows:
                self.text_display.insert(tk.END, "No students in database.\n")
            else:
                header = f"{'ID':<5} {'Name':<20} {'Age':<5} {'Grade':<8} {'Email':<25}\n"
                self.text_display.insert(tk.END, header)
                self.text_display.insert(tk.END, "=" * 70 + "\n")
                
                for row in rows:
                    id_, name, age, grade, email = row
                    line = f"{id_:<5} {name:<20} {age or 'N/A':<5} {grade or 'N/A':<8} {email or 'N/A':<25}\n"
                    self.text_display.insert(tk.END, line)
                
                self.text_display.insert(tk.END, f"\nTotal students: {len(rows)}")
            
            conn.close()
            
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))
    
    def clear_all(self):
        """Clear all records from database"""
        if messagebox.askyesno("Confirm", "Delete ALL students from database?"):
            try:
                conn = sqlite3.connect(DB_FILE)
                cursor = conn.cursor()
                cursor.execute("DELETE FROM students")
                conn.commit()
                conn.close()
                
                messagebox.showinfo("Success", "All records deleted!")
                self.load_records()
                
            except sqlite3.Error as e:
                messagebox.showerror("Database Error", str(e))

# =============================================================================
# EXAMPLE 3: Search Records
# =============================================================================

class SearchApp:
    """Search database records"""
    
    def __init__(self, root):
        self.root = root
        root.title("Example 3: Search Database")
        root.geometry("550x450")
        
        tk.Label(root, text="Search Students", font=('Arial', 14, 'bold')).pack(pady=15)
        
        # Search controls
        search_frame = tk.Frame(root)
        search_frame.pack(pady=10)
        
        tk.Label(search_frame, text="Search:").pack(side=tk.LEFT)
        
        self.search_entry = tk.Entry(search_frame, width=30, font=('Arial', 11))
        self.search_entry.pack(side=tk.LEFT, padx=10)
        self.search_entry.bind('<Return>', lambda e: self.search())
        
        tk.Button(search_frame, text="🔍 Search", command=self.search,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold')).pack(side=tk.LEFT)
        
        tk.Button(search_frame, text="Show All", command=self.show_all,
                 bg='#95a5a6', fg='white', font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
        
        # Results display
        tk.Label(root, text="Results:", font=('Arial', 10)).pack(anchor='w', padx=20, pady=(10, 0))
        
        text_frame = tk.Frame(root)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.results_text = tk.Text(text_frame, yscrollcommand=scrollbar.set,
                                    font=('Courier', 9), wrap=tk.WORD)
        self.results_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.results_text.yview)
        
        # Status
        self.status = tk.Label(root, text="", font=('Arial', 9), fg='blue')
        self.status.pack(pady=5)
        
        # Show all on start
        self.show_all()
    
    def search(self):
        """Search for students"""
        query = self.search_entry.get().strip()
        
        if not query:
            self.show_all()
            return
        
        self.results_text.delete(1.0, tk.END)
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            
            # Search in name, grade, or email
            cursor.execute("""
                SELECT * FROM students 
                WHERE name LIKE ? OR grade LIKE ? OR email LIKE ?
                ORDER BY name
            """, (f'%{query}%', f'%{query}%', f'%{query}%'))
            
            rows = cursor.fetchall()
            
            if not rows:
                self.results_text.insert(tk.END, f"No students found matching '{query}'")
                self.status.config(text="No results", fg='red')
            else:
                for row in rows:
                    id_, name, age, grade, email = row
                    text = f"ID: {id_}\n"
                    text += f"Name: {name}\n"
                    text += f"Age: {age or 'N/A'}\n"
                    text += f"Grade: {grade or 'N/A'}\n"
                    text += f"Email: {email or 'N/A'}\n"
                    text += "-" * 50 + "\n"
                    self.results_text.insert(tk.END, text)
                
                self.status.config(text=f"Found {len(rows)} student(s)", fg='green')
            
            conn.close()
            
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))
    
    def show_all(self):
        """Show all students"""
        self.search_entry.delete(0, tk.END)
        self.results_text.delete(1.0, tk.END)
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM students ORDER BY name")
            rows = cursor.fetchall()
            
            if not rows:
                self.results_text.insert(tk.END, "No students in database.")
                self.status.config(text="Database is empty", fg='grey')
            else:
                for row in rows:
                    id_, name, age, grade, email = row
                    text = f"[{id_}] {name} - Age: {age or 'N/A'}, Grade: {grade or 'N/A'}\n"
                    self.results_text.insert(tk.END, text)
                
                self.status.config(text=f"Total: {len(rows)} student(s)", fg='blue')
            
            conn.close()
            
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

# =============================================================================
# MAIN MENU
# =============================================================================

def main():
    """Main menu"""
    # Initialize database
    init_database()
    
    root = tk.Tk()
    root.title("Lesson 13.1: Basic Database Operations")
    root.geometry("500x400")
    root.config(bg='white')
    
    tk.Label(root, text="Database Operations", font=('Arial', 20, 'bold'), 
             bg='white').pack(pady=30)
    
    def open_example(example_class):
        window = tk.Toplevel(root)
        example_class(window)
    
    examples = [
        ("Insert Data", InsertFormApp, "Add new students to database"),
        ("Display All Records", DisplayRecordsApp, "View all students"),
        ("Search Database", SearchApp, "Search for specific students")
    ]
    
    for title, example_class, description in examples:
        frame = tk.Frame(root, bg='white')
        frame.pack(fill=tk.X, padx=40, pady=10)
        
        btn = tk.Button(frame, text=title, 
                       command=lambda cls=example_class: open_example(cls),
                       bg='#3498db', fg='white', font=('Arial', 11, 'bold'),
                       cursor='hand2', width=25, anchor='w', pady=8)
        btn.pack(fill=tk.X)
        
        tk.Label(frame, text=description, bg='white', fg='grey', 
                font=('Arial', 9, 'italic')).pack(anchor='w', padx=10)
    
    # Database info
    info_frame = tk.LabelFrame(root, text="Database Info", bg='white', padx=15, pady=10)
    info_frame.pack(fill=tk.X, padx=40, pady=20)
    
    if os.path.exists(DB_FILE):
        size = os.path.getsize(DB_FILE)
        tk.Label(info_frame, text=f"📁 Database: {DB_FILE}", bg='white', 
                font=('Courier', 9)).pack(anchor='w')
        tk.Label(info_frame, text=f"💾 Size: {size} bytes", bg='white', 
                font=('Courier', 9)).pack(anchor='w')
    else:
        tk.Label(info_frame, text="Database will be created on first use", 
                bg='white', fg='grey', font=('Arial', 9)).pack()
    
    root.mainloop()

if __name__ == "__main__":
    main()
