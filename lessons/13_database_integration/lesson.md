# Lesson 13: Database Integration

## 🎯 Learning Objectives
- Integrate SQLite databases with Tkinter applications
- Perform CRUD operations (Create, Read, Update, Delete)
- Display database data in Treeview widgets
- Build forms that save/load from databases
- Handle database errors gracefully

---

## 💾 Why Databases?

Databases allow your applications to:
- **Persist data** between sessions
- **Store large amounts** of structured data
- **Search and filter** data efficiently
- **Share data** between different parts of your app
- **Maintain relationships** between data

---

## 🗄️ SQLite with Python

SQLite is perfect for desktop applications:
- **No server required** - database is a single file
- **Built into Python** - no installation needed
- **Fast and reliable**
- **Cross-platform**

### Basic SQLite Operations

```python
import sqlite3

# Connect to database (creates file if doesn't exist)
conn = sqlite3.connect('mydata.db')
cursor = conn.cursor()

# Create table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE,
        age INTEGER
    )
''')

# Insert data
cursor.execute("INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
               ("John Doe", "john@example.com", 30))

# Read data
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

# Update data
cursor.execute("UPDATE users SET age = ? WHERE name = ?", (31, "John Doe"))

# Delete data
cursor.execute("DELETE FROM users WHERE id = ?", (1,))

# Always commit changes
conn.commit()

# Close connection
conn.close()
```

---

## 🌳 Treeview Widget

The Treeview widget displays tabular data - perfect for database results!

### Basic Treeview

```python
from tkinter import ttk

# Create treeview
tree = ttk.Treeview(root, columns=('name', 'email', 'age'), show='headings')

# Define headings
tree.heading('name', text='Name')
tree.heading('email', text='Email')
tree.heading('age', text='Age')

# Define column widths
tree.column('name', width=150)
tree.column('email', width=200)
tree.column('age', width=80)

# Insert data
tree.insert('', tk.END, values=('John Doe', 'john@example.com', 30))

tree.pack()
```

---

## 🏗️ Database Application Pattern

### Pattern: Database Manager Class

```python
class DatabaseManager:
    """Handles all database operations"""
    
    def __init__(self, db_file):
        self.db_file = db_file
        self.create_tables()
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_file)
    
    def create_tables(self):
        """Create tables if they don't exist"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT,
                email TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_contact(self, name, phone, email):
        """Add a new contact"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                "INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
                (name, phone, email)
            )
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()
    
    def get_all_contacts(self):
        """Get all contacts"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM contacts ORDER BY name")
        rows = cursor.fetchall()
        
        conn.close()
        return rows
    
    def update_contact(self, contact_id, name, phone, email):
        """Update a contact"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                "UPDATE contacts SET name=?, phone=?, email=? WHERE id=?",
                (name, phone, email, contact_id)
            )
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()
    
    def delete_contact(self, contact_id):
        """Delete a contact"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("DELETE FROM contacts WHERE id=?", (contact_id,))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()
```

---

## 🔄 CRUD Operations

### Create (INSERT)
```python
def add_record():
    name = name_entry.get()
    email = email_entry.get()
    
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", 
                   (name, email))
    conn.commit()
    conn.close()
    
    load_data()  # Refresh display
```

### Read (SELECT)
```python
def load_data():
    # Clear treeview
    for item in tree.get_children():
        tree.delete(item)
    
    # Load from database
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    
    for row in cursor.fetchall():
        tree.insert('', tk.END, values=row)
    
    conn.close()
```

### Update
```python
def update_record():
    selected = tree.selection()[0]
    record_id = tree.item(selected)['values'][0]
    
    new_name = name_entry.get()
    new_email = email_entry.get()
    
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET name=?, email=? WHERE id=?",
                   (new_name, new_email, record_id))
    conn.commit()
    conn.close()
    
    load_data()
```

### Delete
```python
def delete_record():
    selected = tree.selection()[0]
    record_id = tree.item(selected)['values'][0]
    
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id=?", (record_id,))
    conn.commit()
    conn.close()
    
    load_data()
```

---

## 🔍 Search and Filter

```python
def search_records(search_term):
    # Clear treeview
    for item in tree.get_children():
        tree.delete(item)
    
    # Search database
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE name LIKE ? OR email LIKE ?",
        (f'%{search_term}%', f'%{search_term}%')
    )
    
    for row in cursor.fetchall():
        tree.insert('', tk.END, values=row)
    
    conn.close()
```

---

## ⚠️ Best Practices

### 1. Always Use Parameterized Queries
```python
# ✅ GOOD - Prevents SQL injection
cursor.execute("SELECT * FROM users WHERE name = ?", (name,))

# ❌ BAD - Vulnerable to SQL injection
cursor.execute(f"SELECT * FROM users WHERE name = '{name}'")
```

### 2. Handle Errors
```python
try:
    cursor.execute("INSERT INTO users (name) VALUES (?)", (name,))
    conn.commit()
except sqlite3.IntegrityError:
    messagebox.showerror("Error", "Name already exists!")
except sqlite3.Error as e:
    messagebox.showerror("Database Error", str(e))
```

### 3. Close Connections
```python
# Use context manager (recommended)
with sqlite3.connect('data.db') as conn:
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    return cursor.fetchall()
# Automatically closes connection
```

### 4. Commit Changes
```python
cursor.execute("INSERT ...")
conn.commit()  # Don't forget this!
```

---

## 📊 Advanced Features

### Foreign Keys
```python
cursor.execute('''
    CREATE TABLE orders (
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        product TEXT,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
''')
```

### Joins
```python
cursor.execute('''
    SELECT users.name, orders.product
    FROM users
    JOIN orders ON users.id = orders.user_id
''')
```

### Aggregation
```python
cursor.execute('''
    SELECT COUNT(*) FROM users
''')
count = cursor.fetchone()[0]
```

---

## 🎯 Common Use Cases

1. **Contact Manager** - Store contacts with search
2. **Inventory System** - Track products and quantities
3. **Task Manager** - Save todos with due dates
4. **Expense Tracker** - Record and analyze expenses
5. **Student Records** - Manage student information

---

## 🚀 Next Steps

In the next lesson, we'll build **games and advanced animations** using Canvas!

---

**Files in this lesson**:
- `01_basic_database.py` - SQLite basics with Tkinter
- `02_treeview_display.py` - Display data in Treeview
- `03_full_crud_app.py` - Complete CRUD application
- `04_exercise.py` - Build a library management system
