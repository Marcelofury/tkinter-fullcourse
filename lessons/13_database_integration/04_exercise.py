"""
Lesson 13 Exercise: Library Management System
Build a complete library system with books, members, and borrowing
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime, timedelta

DB_FILE = 'library.db'

# Initialize database
def init_database():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Books table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            isbn TEXT UNIQUE,
            copies INTEGER DEFAULT 1,
            available INTEGER DEFAULT 1
        )
    ''')
    
    # Members table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE,
            phone TEXT,
            joined_date TEXT DEFAULT CURRENT_DATE
        )
    ''')
    
    # Borrowing table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS borrowings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER,
            member_id INTEGER,
            borrow_date TEXT,
            due_date TEXT,
            return_date TEXT,
            FOREIGN KEY (book_id) REFERENCES books(id),
            FOREIGN KEY (member_id) REFERENCES members(id)
        )
    ''')
    
    conn.commit()
    conn.close()

init_database()

# =============================================================================
# LIBRARY MANAGEMENT SYSTEM
# =============================================================================

class LibraryApp:
    def __init__(self, root):
        self.root = root
        root.title("Exercise: Library Management System")
        root.geometry("1000x700")
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_books_tab()
        self.create_members_tab()
        self.create_borrowing_tab()
        
        # Status bar
        self.status = tk.Label(root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status.pack(side=tk.BOTTOM, fill=tk.X)
    
    def create_books_tab(self):
        """Books management tab"""
        books_tab = ttk.Frame(self.notebook)
        self.notebook.add(books_tab, text="📚 Books")
        
        # Form frame
        form_frame = tk.LabelFrame(books_tab, text="Book Details", padx=15, pady=15)
        form_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)
        
        tk.Label(form_frame, text="Title:").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.book_title = tk.Entry(form_frame, width=30)
        self.book_title.grid(row=0, column=1, pady=5)
        
        tk.Label(form_frame, text="Author:").grid(row=1, column=0, sticky='e', padx=5, pady=5)
        self.book_author = tk.Entry(form_frame, width=30)
        self.book_author.grid(row=1, column=1, pady=5)
        
        tk.Label(form_frame, text="ISBN:").grid(row=2, column=0, sticky='e', padx=5, pady=5)
        self.book_isbn = tk.Entry(form_frame, width=30)
        self.book_isbn.grid(row=2, column=1, pady=5)
        
        tk.Label(form_frame, text="Copies:").grid(row=3, column=0, sticky='e', padx=5, pady=5)
        self.book_copies = tk.Spinbox(form_frame, from_=1, to=50, width=28)
        self.book_copies.grid(row=3, column=1, pady=5)
        
        btn_frame = tk.Frame(form_frame)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=15)
        
        tk.Button(btn_frame, text="Add Book", command=self.add_book,
                 bg='#27ae60', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Clear", command=self.clear_book_form,
                 bg='#95a5a6', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        
        # Treeview frame
        tree_frame = tk.Frame(books_tab)
        tree_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Scrollbars
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        self.books_tree = ttk.Treeview(tree_frame,
                                      columns=('ID', 'Title', 'Author', 'ISBN', 'Copies', 'Available'),
                                      show='headings', yscrollcommand=vsb.set)
        vsb.config(command=self.books_tree.yview)
        
        for col in ('ID', 'Title', 'Author', 'ISBN', 'Copies', 'Available'):
            self.books_tree.heading(col, text=col)
        
        self.books_tree.column('ID', width=50)
        self.books_tree.column('Title', width=200)
        self.books_tree.column('Author', width=150)
        self.books_tree.column('ISBN', width=120)
        self.books_tree.column('Copies', width=80)
        self.books_tree.column('Available', width=80)
        
        self.books_tree.pack(fill=tk.BOTH, expand=True)
        
        self.load_books()
    
    def create_members_tab(self):
        """Members management tab"""
        members_tab = ttk.Frame(self.notebook)
        self.notebook.add(members_tab, text="👥 Members")
        
        # Form
        form_frame = tk.LabelFrame(members_tab, text="Member Details", padx=15, pady=15)
        form_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)
        
        tk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.member_name = tk.Entry(form_frame, width=30)
        self.member_name.grid(row=0, column=1, pady=5)
        
        tk.Label(form_frame, text="Email:").grid(row=1, column=0, sticky='e', padx=5, pady=5)
        self.member_email = tk.Entry(form_frame, width=30)
        self.member_email.grid(row=1, column=1, pady=5)
        
        tk.Label(form_frame, text="Phone:").grid(row=2, column=0, sticky='e', padx=5, pady=5)
        self.member_phone = tk.Entry(form_frame, width=30)
        self.member_phone.grid(row=2, column=1, pady=5)
        
        btn_frame = tk.Frame(form_frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=15)
        
        tk.Button(btn_frame, text="Add Member", command=self.add_member,
                 bg='#3498db', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Clear", command=self.clear_member_form,
                 bg='#95a5a6', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        
        # Treeview
        tree_frame = tk.Frame(members_tab)
        tree_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.members_tree = ttk.Treeview(tree_frame,
                                        columns=('ID', 'Name', 'Email', 'Phone', 'Joined'),
                                        show='headings', yscrollcommand=vsb.set)
        vsb.config(command=self.members_tree.yview)
        
        for col in ('ID', 'Name', 'Email', 'Phone', 'Joined'):
            self.members_tree.heading(col, text=col)
        
        self.members_tree.pack(fill=tk.BOTH, expand=True)
        
        self.load_members()
    
    def create_borrowing_tab(self):
        """Borrowing management tab"""
        borrow_tab = ttk.Frame(self.notebook)
        self.notebook.add(borrow_tab, text="📖 Borrowing")
        
        # Borrow form
        form_frame = tk.LabelFrame(borrow_tab, text="Borrow Book", padx=15, pady=15)
        form_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)
        
        tk.Label(form_frame, text="Book ID:").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.borrow_book_id = tk.Entry(form_frame, width=30)
        self.borrow_book_id.grid(row=0, column=1, pady=5)
        
        tk.Label(form_frame, text="Member ID:").grid(row=1, column=0, sticky='e', padx=5, pady=5)
        self.borrow_member_id = tk.Entry(form_frame, width=30)
        self.borrow_member_id.grid(row=1, column=1, pady=5)
        
        tk.Label(form_frame, text="Days:").grid(row=2, column=0, sticky='e', padx=5, pady=5)
        self.borrow_days = tk.Spinbox(form_frame, from_=7, to=30, width=28)
        self.borrow_days.delete(0, tk.END)
        self.borrow_days.insert(0, 14)
        self.borrow_days.grid(row=2, column=1, pady=5)
        
        btn_frame = tk.Frame(form_frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=15)
        
        tk.Button(btn_frame, text="Borrow", command=self.borrow_book,
                 bg='#e67e22', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Return", command=self.return_book,
                 bg='#16a085', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        
        # Treeview
        tree_frame = tk.Frame(borrow_tab)
        tree_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.borrow_tree = ttk.Treeview(tree_frame,
                                       columns=('ID', 'Book', 'Member', 'Borrowed', 'Due', 'Returned'),
                                       show='headings', yscrollcommand=vsb.set)
        vsb.config(command=self.borrow_tree.yview)
        
        for col in ('ID', 'Book', 'Member', 'Borrowed', 'Due', 'Returned'):
            self.borrow_tree.heading(col, text=col)
        
        self.borrow_tree.pack(fill=tk.BOTH, expand=True)
        
        self.load_borrowings()
    
    def add_book(self):
        """Add a book to the library"""
        title = self.book_title.get().strip()
        author = self.book_author.get().strip()
        isbn = self.book_isbn.get().strip()
        copies = self.book_copies.get()
        
        if not (title and author):
            messagebox.showwarning("Missing Data", "Title and Author are required!")
            return
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO books (title, author, isbn, copies, available) VALUES (?, ?, ?, ?, ?)",
                (title, author, isbn, copies, copies)
            )
            conn.commit()
            conn.close()
            
            self.load_books()
            self.clear_book_form()
            self.status.config(text=f"✅ Book added: {title}")
            messagebox.showinfo("Success", "Book added successfully!")
        except sqlite3.Error as e:
            messagebox.showerror("Error", str(e))
    
    def add_member(self):
        """Add a library member"""
        name = self.member_name.get().strip()
        email = self.member_email.get().strip()
        phone = self.member_phone.get().strip()
        
        if not name:
            messagebox.showwarning("Missing Data", "Name is required!")
            return
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO members (name, email, phone, joined_date) VALUES (?, ?, ?, ?)",
                (name, email, phone, datetime.now().strftime('%Y-%m-%d'))
            )
            conn.commit()
            conn.close()
            
            self.load_members()
            self.clear_member_form()
            self.status.config(text=f"✅ Member added: {name}")
            messagebox.showinfo("Success", "Member added successfully!")
        except sqlite3.Error as e:
            messagebox.showerror("Error", str(e))
    
    def borrow_book(self):
        """Borrow a book"""
        book_id = self.borrow_book_id.get().strip()
        member_id = self.borrow_member_id.get().strip()
        days = int(self.borrow_days.get())
        
        if not (book_id and member_id):
            messagebox.showwarning("Missing Data", "Book ID and Member ID are required!")
            return
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            
            # Check book availability
            cursor.execute("SELECT available FROM books WHERE id=?", (book_id,))
            result = cursor.fetchone()
            if not result or result[0] <= 0:
                messagebox.showerror("Error", "Book not available!")
                conn.close()
                return
            
            # Create borrowing record
            borrow_date = datetime.now()
            due_date = borrow_date + timedelta(days=days)
            
            cursor.execute(
                "INSERT INTO borrowings (book_id, member_id, borrow_date, due_date) VALUES (?, ?, ?, ?)",
                (book_id, member_id, borrow_date.strftime('%Y-%m-%d'), due_date.strftime('%Y-%m-%d'))
            )
            
            # Update book availability
            cursor.execute("UPDATE books SET available = available - 1 WHERE id=?", (book_id,))
            
            conn.commit()
            conn.close()
            
            self.load_books()
            self.load_borrowings()
            self.status.config(text=f"✅ Book borrowed")
            messagebox.showinfo("Success", f"Book borrowed! Due date: {due_date.strftime('%Y-%m-%d')}")
        except sqlite3.Error as e:
            messagebox.showerror("Error", str(e))
    
    def return_book(self):
        """Return a borrowed book"""
        selection = self.borrow_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a borrowing record!")
            return
        
        borrow_id = self.borrow_tree.item(selection[0])['values'][0]
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            
            # Get book_id
            cursor.execute("SELECT book_id FROM borrowings WHERE id=?", (borrow_id,))
            book_id = cursor.fetchone()[0]
            
            # Update borrowing record
            cursor.execute(
                "UPDATE borrowings SET return_date=? WHERE id=?",
                (datetime.now().strftime('%Y-%m-%d'), borrow_id)
            )
            
            # Update book availability
            cursor.execute("UPDATE books SET available = available + 1 WHERE id=?", (book_id,))
            
            conn.commit()
            conn.close()
            
            self.load_books()
            self.load_borrowings()
            self.status.config(text=f"✅ Book returned")
            messagebox.showinfo("Success", "Book returned successfully!")
        except sqlite3.Error as e:
            messagebox.showerror("Error", str(e))
    
    def load_books(self):
        """Load books into treeview"""
        for item in self.books_tree.get_children():
            self.books_tree.delete(item)
        
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books")
        for row in cursor.fetchall():
            self.books_tree.insert('', tk.END, values=row)
        conn.close()
    
    def load_members(self):
        """Load members into treeview"""
        for item in self.members_tree.get_children():
            self.members_tree.delete(item)
        
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM members")
        for row in cursor.fetchall():
            self.members_tree.insert('', tk.END, values=row)
        conn.close()
    
    def load_borrowings(self):
        """Load borrowings into treeview"""
        for item in self.borrow_tree.get_children():
            self.borrow_tree.delete(item)
        
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT b.id, bk.title, m.name, b.borrow_date, b.due_date, 
                   COALESCE(b.return_date, 'Not Returned')
            FROM borrowings b
            JOIN books bk ON b.book_id = bk.id
            JOIN members m ON b.member_id = m.id
            ORDER BY b.id DESC
        """)
        for row in cursor.fetchall():
            self.borrow_tree.insert('', tk.END, values=row)
        conn.close()
    
    def clear_book_form(self):
        self.book_title.delete(0, tk.END)
        self.book_author.delete(0, tk.END)
        self.book_isbn.delete(0, tk.END)
    
    def clear_member_form(self):
        self.member_name.delete(0, tk.END)
        self.member_email.delete(0, tk.END)
        self.member_phone.delete(0, tk.END)

def main():
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
