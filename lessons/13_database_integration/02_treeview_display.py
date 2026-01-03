"""
Lesson 13.2: Treeview Display
Display database data in Treeview widget with full CRUD operations
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

DB_FILE = 'contacts.db'

# Initialize database
def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            company TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# =============================================================================
# COMPLETE CRUD APPLICATION WITH TREEVIEW
# =============================================================================

class ContactManagerApp:
    """Complete contact manager with Treeview"""
    
    def __init__(self, root):
        self.root = root
        root.title("Lesson 13.2: Contact Manager with Treeview")
        root.geometry("900x600")
        
        # Title
        title_frame = tk.Frame(root, bg='#2c3e50', height=60)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="📇 Contact Manager", 
                font=('Arial', 18, 'bold'), bg='#2c3e50', fg='white').pack(pady=15)
        
        # Main container
        main_container = tk.Frame(root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left side - Form
        form_frame = tk.LabelFrame(main_container, text="Contact Details", 
                                   font=('Arial', 11, 'bold'), padx=15, pady=15)
        form_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10))
        
        # Form fields
        tk.Label(form_frame, text="Name *", anchor='w').pack(fill=tk.X, pady=(0, 5))
        self.name_entry = tk.Entry(form_frame, font=('Arial', 11))
        self.name_entry.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(form_frame, text="Phone", anchor='w').pack(fill=tk.X, pady=(0, 5))
        self.phone_entry = tk.Entry(form_frame, font=('Arial', 11))
        self.phone_entry.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(form_frame, text="Email", anchor='w').pack(fill=tk.X, pady=(0, 5))
        self.email_entry = tk.Entry(form_frame, font=('Arial', 11))
        self.email_entry.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(form_frame, text="Company", anchor='w').pack(fill=tk.X, pady=(0, 5))
        self.company_entry = tk.Entry(form_frame, font=('Arial', 11))
        self.company_entry.pack(fill=tk.X, pady=(0, 10))
        
        # Buttons
        btn_frame = tk.Frame(form_frame)
        btn_frame.pack(fill=tk.X, pady=20)
        
        self.add_btn = tk.Button(btn_frame, text="➕ Add", command=self.add_contact,
                                bg='#27ae60', fg='white', font=('Arial', 10, 'bold'))
        self.add_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        self.update_btn = tk.Button(btn_frame, text="✏️ Update", command=self.update_contact,
                                    bg='#3498db', fg='white', font=('Arial', 10, 'bold'),
                                    state=tk.DISABLED)
        self.update_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        self.delete_btn = tk.Button(btn_frame, text="🗑️ Delete", command=self.delete_contact,
                                    bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'),
                                    state=tk.DISABLED)
        self.delete_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 0))
        
        tk.Button(form_frame, text="Clear Form", command=self.clear_form,
                 bg='#95a5a6', fg='white', font=('Arial', 10, 'bold')).pack(fill=tk.X)
        
        # Right side - Treeview
        tree_frame = tk.LabelFrame(main_container, text="All Contacts", 
                                   font=('Arial', 11, 'bold'), padx=10, pady=10)
        tree_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Search bar
        search_frame = tk.Frame(tree_frame)
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(search_frame, text="🔍").pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.load_contacts())
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, 
                               font=('Arial', 10))
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        # Treeview
        tree_container = tk.Frame(tree_frame)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars
        vsb = ttk.Scrollbar(tree_container, orient="vertical")
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        
        hsb = ttk.Scrollbar(tree_container, orient="horizontal")
        hsb.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Create treeview
        self.tree = ttk.Treeview(tree_container, 
                                columns=('ID', 'Name', 'Phone', 'Email', 'Company'),
                                show='headings',
                                yscrollcommand=vsb.set,
                                xscrollcommand=hsb.set)
        
        vsb.config(command=self.tree.yview)
        hsb.config(command=self.tree.xview)
        
        # Define headings
        self.tree.heading('ID', text='ID')
        self.tree.heading('Name', text='Name')
        self.tree.heading('Phone', text='Phone')
        self.tree.heading('Email', text='Email')
        self.tree.heading('Company', text='Company')
        
        # Define columns
        self.tree.column('ID', width=50, anchor='center')
        self.tree.column('Name', width=150)
        self.tree.column('Phone', width=120)
        self.tree.column('Email', width=180)
        self.tree.column('Company', width=150)
        
        # Alternating row colors
        self.tree.tag_configure('oddrow', background='#f0f0f0')
        self.tree.tag_configure('evenrow', background='white')
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Bind selection event
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
        
        # Status bar
        self.status = tk.Label(root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Load contacts
        self.load_contacts()
        self.selected_id = None
    
    def load_contacts(self):
        """Load contacts from database into treeview"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        search_term = self.search_var.get()
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            
            if search_term:
                cursor.execute("""
                    SELECT * FROM contacts 
                    WHERE name LIKE ? OR phone LIKE ? OR email LIKE ? OR company LIKE ?
                    ORDER BY name
                """, (f'%{search_term}%', f'%{search_term}%', 
                      f'%{search_term}%', f'%{search_term}%'))
            else:
                cursor.execute("SELECT * FROM contacts ORDER BY name")
            
            rows = cursor.fetchall()
            
            for idx, row in enumerate(rows):
                tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
                self.tree.insert('', tk.END, values=row, tags=(tag,))
            
            conn.close()
            
            self.status.config(text=f"Loaded {len(rows)} contact(s)")
            
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))
    
    def add_contact(self):
        """Add new contact"""
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        company = self.company_entry.get().strip()
        
        if not name:
            messagebox.showwarning("Missing Data", "Name is required!")
            self.name_entry.focus()
            return
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            
            cursor.execute(
                "INSERT INTO contacts (name, phone, email, company) VALUES (?, ?, ?, ?)",
                (name, phone, email, company)
            )
            
            conn.commit()
            conn.close()
            
            self.load_contacts()
            self.clear_form()
            self.status.config(text=f"✅ Added: {name}")
            messagebox.showinfo("Success", "Contact added successfully!")
            
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))
    
    def update_contact(self):
        """Update selected contact"""
        if not self.selected_id:
            return
        
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        company = self.company_entry.get().strip()
        
        if not name:
            messagebox.showwarning("Missing Data", "Name is required!")
            return
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            
            cursor.execute(
                "UPDATE contacts SET name=?, phone=?, email=?, company=? WHERE id=?",
                (name, phone, email, company, self.selected_id)
            )
            
            conn.commit()
            conn.close()
            
            self.load_contacts()
            self.clear_form()
            self.status.config(text=f"✅ Updated: {name}")
            messagebox.showinfo("Success", "Contact updated successfully!")
            
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))
    
    def delete_contact(self):
        """Delete selected contact"""
        if not self.selected_id:
            return
        
        name = self.name_entry.get()
        
        if messagebox.askyesno("Confirm Delete", f"Delete contact '{name}'?"):
            try:
                conn = sqlite3.connect(DB_FILE)
                cursor = conn.cursor()
                
                cursor.execute("DELETE FROM contacts WHERE id=?", (self.selected_id,))
                
                conn.commit()
                conn.close()
                
                self.load_contacts()
                self.clear_form()
                self.status.config(text=f"🗑️ Deleted: {name}")
                
            except sqlite3.Error as e:
                messagebox.showerror("Database Error", str(e))
    
    def on_select(self, event):
        """Handle treeview selection"""
        selection = self.tree.selection()
        
        if selection:
            item = self.tree.item(selection[0])
            values = item['values']
            
            self.selected_id = values[0]
            
            # Populate form
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, values[1])
            
            self.phone_entry.delete(0, tk.END)
            self.phone_entry.insert(0, values[2] or '')
            
            self.email_entry.delete(0, tk.END)
            self.email_entry.insert(0, values[3] or '')
            
            self.company_entry.delete(0, tk.END)
            self.company_entry.insert(0, values[4] or '')
            
            # Enable update/delete buttons
            self.update_btn.config(state=tk.NORMAL)
            self.delete_btn.config(state=tk.NORMAL)
            self.add_btn.config(state=tk.DISABLED)
    
    def clear_form(self):
        """Clear form and reset buttons"""
        self.name_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.company_entry.delete(0, tk.END)
        
        self.selected_id = None
        self.add_btn.config(state=tk.NORMAL)
        self.update_btn.config(state=tk.DISABLED)
        self.delete_btn.config(state=tk.DISABLED)
        
        # Clear selection
        for item in self.tree.selection():
            self.tree.selection_remove(item)

# =============================================================================
# MAIN
# =============================================================================

def main():
    root = tk.Tk()
    app = ContactManagerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
