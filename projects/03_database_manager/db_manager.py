"""
Final Project 3: Database Manager
SQLite database browser and manager with GUI
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
import sqlite3
import csv
import json

class DatabaseManager:
    """Main Database Manager Application"""
    
    def __init__(self, root):
        self.root = root
        root.title("🗄️ SQLite Database Manager")
        root.geometry("1100x700")
        root.config(bg='#ecf0f1')
        
        self.current_db = None
        self.connection = None
        self.current_table = None
        
        # Create UI
        self.create_menu()
        self.create_toolbar()
        self.create_main_content()
        self.create_status_bar()
    
    def create_menu(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open Database", command=self.open_database)
        file_menu.add_command(label="New Database", command=self.new_database)
        file_menu.add_command(label="Close Database", command=self.close_database)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Table menu
        table_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Table", menu=table_menu)
        table_menu.add_command(label="Create Table", command=self.create_table_dialog)
        table_menu.add_command(label="Drop Table", command=self.drop_table)
        table_menu.add_command(label="Export to CSV", command=self.export_csv)
        
        # Query menu
        query_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Query", menu=query_menu)
        query_menu.add_command(label="Execute SQL", command=self.show_sql_dialog)
        query_menu.add_command(label="Refresh", command=self.refresh_current_table)
    
    def create_toolbar(self):
        """Create toolbar"""
        toolbar = tk.Frame(self.root, bg='#34495e', height=50)
        toolbar.pack(fill=tk.X)
        toolbar.pack_propagate(False)
        
        buttons = [
            ("📁 Open DB", self.open_database, '#3498db'),
            ("➕ New DB", self.new_database, '#27ae60'),
            ("📊 New Table", self.create_table_dialog, '#9b59b6'),
            ("💾 Export CSV", self.export_csv, '#f39c12'),
            ("⚡ Run SQL", self.show_sql_dialog, '#e67e22'),
            ("🔄 Refresh", self.refresh_current_table, '#16a085'),
        ]
        
        for text, command, color in buttons:
            tk.Button(toolbar, text=text, command=command,
                     bg=color, fg='white', font=('Arial', 9, 'bold'),
                     relief=tk.FLAT, cursor='hand2', padx=10).pack(
                     side=tk.LEFT, padx=2, pady=5)
        
        # Database name label
        self.db_label = tk.Label(toolbar, text="No database loaded",
                                bg='#34495e', fg='white',
                                font=('Arial', 10, 'bold'))
        self.db_label.pack(side=tk.RIGHT, padx=10)
    
    def create_main_content(self):
        """Create main content area"""
        main_frame = tk.Frame(self.root, bg='#ecf0f1')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Left panel - Tables list
        left_panel = tk.Frame(main_frame, bg='white', width=200)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 5))
        left_panel.pack_propagate(False)
        
        tk.Label(left_panel, text="Tables", font=('Arial', 12, 'bold'),
                bg='#3498db', fg='white', pady=10).pack(fill=tk.X)
        
        # Tables listbox
        list_frame = tk.Frame(left_panel, bg='white')
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.tables_list = tk.Listbox(list_frame, font=('Arial', 10),
                                      yscrollcommand=scrollbar.set)
        self.tables_list.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.tables_list.yview)
        
        self.tables_list.bind('<<ListboxSelect>>', self.on_table_select)
        
        # Right panel - Data view
        right_panel = tk.Frame(main_frame, bg='white')
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Table info
        info_frame = tk.Frame(right_panel, bg='#3498db', height=40)
        info_frame.pack(fill=tk.X)
        info_frame.pack_propagate(False)
        
        self.table_label = tk.Label(info_frame, text="Select a table",
                                    font=('Arial', 12, 'bold'),
                                    bg='#3498db', fg='white')
        self.table_label.pack(side=tk.LEFT, padx=10, pady=8)
        
        self.record_count_label = tk.Label(info_frame, text="",
                                           bg='#3498db', fg='white',
                                           font=('Arial', 10))
        self.record_count_label.pack(side=tk.RIGHT, padx=10)
        
        # Treeview for data
        tree_frame = tk.Frame(right_panel, bg='white')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Scrollbars
        v_scroll = tk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        h_scroll = tk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        
        self.data_tree = ttk.Treeview(tree_frame,
                                     yscrollcommand=v_scroll.set,
                                     xscrollcommand=h_scroll.set)
        
        v_scroll.config(command=self.data_tree.yview)
        h_scroll.config(command=self.data_tree.xview)
        
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.data_tree.pack(fill=tk.BOTH, expand=True)
        
        # Buttons for data operations
        btn_frame = tk.Frame(right_panel, bg='white')
        btn_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Button(btn_frame, text="➕ Insert Row", command=self.insert_row_dialog,
                 bg='#27ae60', fg='white', width=12).pack(side=tk.LEFT, padx=2)
        
        tk.Button(btn_frame, text="✏️ Edit Row", command=self.edit_row_dialog,
                 bg='#f39c12', fg='white', width=12).pack(side=tk.LEFT, padx=2)
        
        tk.Button(btn_frame, text="🗑️ Delete Row", command=self.delete_row,
                 bg='#e74c3c', fg='white', width=12).pack(side=tk.LEFT, padx=2)
        
        tk.Button(btn_frame, text="🔍 View Schema", command=self.view_schema,
                 bg='#9b59b6', fg='white', width=12).pack(side=tk.LEFT, padx=2)
    
    def create_status_bar(self):
        """Create status bar"""
        self.status_bar = tk.Label(self.root, text="Ready", bg='#34495e',
                                  fg='white', anchor='w', padx=10, pady=5)
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
    
    def open_database(self):
        """Open existing database"""
        filename = filedialog.askopenfilename(
            title="Open Database",
            filetypes=[("SQLite Database", "*.db *.sqlite"), ("All Files", "*.*")]
        )
        
        if filename:
            self.load_database(filename)
    
    def new_database(self):
        """Create new database"""
        filename = filedialog.asksaveasfilename(
            title="New Database",
            defaultextension=".db",
            filetypes=[("SQLite Database", "*.db"), ("All Files", "*.*")]
        )
        
        if filename:
            try:
                conn = sqlite3.connect(filename)
                conn.close()
                self.load_database(filename)
                messagebox.showinfo("Success", "New database created!")
            except Exception as e:
                messagebox.showerror("Error", f"Cannot create database:\n{str(e)}")
    
    def load_database(self, filename):
        """Load database and display tables"""
        try:
            if self.connection:
                self.connection.close()
            
            self.connection = sqlite3.connect(filename)
            self.current_db = filename
            
            # Update UI
            import os
            self.db_label.config(text=f"📁 {os.path.basename(filename)}")
            
            # Load tables
            self.load_tables()
            
            self.status_bar.config(text=f"Loaded: {filename}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Cannot load database:\n{str(e)}")
    
    def close_database(self):
        """Close current database"""
        if self.connection:
            self.connection.close()
            self.connection = None
            self.current_db = None
            self.current_table = None
            
            self.tables_list.delete(0, tk.END)
            self.data_tree.delete(*self.data_tree.get_children())
            self.db_label.config(text="No database loaded")
            self.table_label.config(text="Select a table")
            self.record_count_label.config(text="")
            self.status_bar.config(text="Database closed")
    
    def load_tables(self):
        """Load all tables in database"""
        if not self.connection:
            return
        
        self.tables_list.delete(0, tk.END)
        
        cursor = self.connection.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
        
        tables = cursor.fetchall()
        
        for table in tables:
            self.tables_list.insert(tk.END, table[0])
    
    def on_table_select(self, event):
        """Handle table selection"""
        selection = self.tables_list.curselection()
        
        if selection:
            table_name = self.tables_list.get(selection[0])
            self.current_table = table_name
            self.load_table_data(table_name)
    
    def load_table_data(self, table_name):
        """Load and display table data"""
        if not self.connection:
            return
        
        try:
            cursor = self.connection.cursor()
            
            # Get column names
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns_info = cursor.fetchall()
            columns = [col[1] for col in columns_info]
            
            # Clear treeview
            self.data_tree.delete(*self.data_tree.get_children())
            
            # Configure columns
            self.data_tree['columns'] = columns
            self.data_tree['show'] = 'headings'
            
            for col in columns:
                self.data_tree.heading(col, text=col)
                self.data_tree.column(col, width=120)
            
            # Load data
            cursor.execute(f"SELECT * FROM {table_name}")
            rows = cursor.fetchall()
            
            for row in rows:
                self.data_tree.insert('', tk.END, values=row)
            
            # Update labels
            self.table_label.config(text=f"Table: {table_name}")
            self.record_count_label.config(text=f"{len(rows)} rows")
            self.status_bar.config(text=f"Loaded {len(rows)} rows from {table_name}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Cannot load table:\n{str(e)}")
    
    def refresh_current_table(self):
        """Refresh current table"""
        if self.current_table:
            self.load_table_data(self.current_table)
    
    def create_table_dialog(self):
        """Show dialog to create new table"""
        if not self.connection:
            messagebox.showwarning("No Database", "Please open a database first")
            return
        
        CreateTableDialog(self.root, self.connection, self.load_tables)
    
    def drop_table(self):
        """Drop selected table"""
        if not self.current_table:
            messagebox.showwarning("No Table", "Please select a table")
            return
        
        if messagebox.askyesno("Confirm", f"Drop table '{self.current_table}'?"):
            try:
                cursor = self.connection.cursor()
                cursor.execute(f"DROP TABLE {self.current_table}")
                self.connection.commit()
                
                self.load_tables()
                self.data_tree.delete(*self.data_tree.get_children())
                self.current_table = None
                self.table_label.config(text="Select a table")
                
                messagebox.showinfo("Success", "Table dropped")
                
            except Exception as e:
                messagebox.showerror("Error", f"Cannot drop table:\n{str(e)}")
    
    def insert_row_dialog(self):
        """Show dialog to insert row"""
        if not self.current_table:
            messagebox.showwarning("No Table", "Please select a table")
            return
        
        InsertRowDialog(self.root, self.connection, self.current_table,
                       self.refresh_current_table)
    
    def edit_row_dialog(self):
        """Edit selected row"""
        selection = self.data_tree.selection()
        
        if not selection:
            messagebox.showwarning("No Selection", "Please select a row to edit")
            return
        
        values = self.data_tree.item(selection[0])['values']
        EditRowDialog(self.root, self.connection, self.current_table,
                     values, self.refresh_current_table)
    
    def delete_row(self):
        """Delete selected row"""
        selection = self.data_tree.selection()
        
        if not selection:
            messagebox.showwarning("No Selection", "Please select a row to delete")
            return
        
        if messagebox.askyesno("Confirm", "Delete selected row?"):
            try:
                values = self.data_tree.item(selection[0])['values']
                
                # Get column names
                columns = self.data_tree['columns']
                
                # Build WHERE clause
                where_parts = [f"{col} = ?" for col in columns]
                where_clause = " AND ".join(where_parts)
                
                cursor = self.connection.cursor()
                cursor.execute(f"DELETE FROM {self.current_table} WHERE {where_clause}",
                             values)
                self.connection.commit()
                
                self.refresh_current_table()
                messagebox.showinfo("Success", "Row deleted")
                
            except Exception as e:
                messagebox.showerror("Error", f"Cannot delete row:\n{str(e)}")
    
    def view_schema(self):
        """View table schema"""
        if not self.current_table:
            messagebox.showwarning("No Table", "Please select a table")
            return
        
        SchemaDialog(self.root, self.connection, self.current_table)
    
    def export_csv(self):
        """Export current table to CSV"""
        if not self.current_table:
            messagebox.showwarning("No Table", "Please select a table")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")]
        )
        
        if filename:
            try:
                cursor = self.connection.cursor()
                cursor.execute(f"SELECT * FROM {self.current_table}")
                
                rows = cursor.fetchall()
                columns = [desc[0] for desc in cursor.description]
                
                with open(filename, 'w', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(columns)
                    writer.writerows(rows)
                
                messagebox.showinfo("Success", f"Exported {len(rows)} rows to CSV")
                
            except Exception as e:
                messagebox.showerror("Error", f"Cannot export:\n{str(e)}")
    
    def show_sql_dialog(self):
        """Show SQL query dialog"""
        if not self.connection:
            messagebox.showwarning("No Database", "Please open a database first")
            return
        
        SQLQueryDialog(self.root, self.connection, self.refresh_current_table)

class CreateTableDialog:
    """Dialog for creating new table"""
    
    def __init__(self, parent, connection, callback):
        self.connection = connection
        self.callback = callback
        
        self.window = tk.Toplevel(parent)
        self.window.title("Create Table")
        self.window.geometry("500x400")
        self.window.transient(parent)
        self.window.grab_set()
        
        # Table name
        tk.Label(self.window, text="Table Name:", font=('Arial', 10, 'bold')).pack(pady=10)
        self.table_name_entry = tk.Entry(self.window, width=30, font=('Arial', 10))
        self.table_name_entry.pack()
        
        # Columns
        tk.Label(self.window, text="Columns (name type):", font=('Arial', 10, 'bold')).pack(pady=10)
        
        self.columns_text = tk.Text(self.window, width=50, height=10, font=('Consolas', 9))
        self.columns_text.pack(padx=20, pady=10)
        
        self.columns_text.insert('1.0', "id INTEGER PRIMARY KEY AUTOINCREMENT\nname TEXT NOT NULL\nemail TEXT")
        
        # Buttons
        btn_frame = tk.Frame(self.window)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Create", command=self.create_table,
                 bg='#27ae60', fg='white', width=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Cancel", command=self.window.destroy,
                 bg='#95a5a6', fg='white', width=15).pack(side=tk.LEFT, padx=5)
    
    def create_table(self):
        """Create the table"""
        table_name = self.table_name_entry.get().strip()
        columns_text = self.columns_text.get('1.0', tk.END).strip()
        
        if not table_name or not columns_text:
            messagebox.showerror("Error", "Table name and columns required")
            return
        
        try:
            sql = f"CREATE TABLE {table_name} ({columns_text})"
            
            cursor = self.connection.cursor()
            cursor.execute(sql)
            self.connection.commit()
            
            self.callback()
            messagebox.showinfo("Success", f"Table '{table_name}' created")
            self.window.destroy()
            
        except Exception as e:
            messagebox.showerror("Error", f"Cannot create table:\n{str(e)}")

class InsertRowDialog:
    """Dialog for inserting row"""
    
    def __init__(self, parent, connection, table_name, callback):
        self.connection = connection
        self.table_name = table_name
        self.callback = callback
        
        self.window = tk.Toplevel(parent)
        self.window.title(f"Insert Row - {table_name}")
        self.window.geometry("400x400")
        self.window.transient(parent)
        
        # Get columns
        cursor = connection.cursor()
        cursor.execute(f"PRAGMA table_info({table_name})")
        self.columns = cursor.fetchall()
        
        # Form
        self.entries = {}
        
        form_frame = tk.Frame(self.window)
        form_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        for i, col in enumerate(self.columns):
            col_name = col[1]
            col_type = col[2]
            
            tk.Label(form_frame, text=f"{col_name} ({col_type}):",
                    font=('Arial', 9)).grid(row=i, column=0, sticky='w', pady=5)
            
            entry = tk.Entry(form_frame, width=30, font=('Arial', 9))
            entry.grid(row=i, column=1, pady=5, padx=10)
            
            self.entries[col_name] = entry
        
        # Buttons
        btn_frame = tk.Frame(self.window)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Insert", command=self.insert_row,
                 bg='#27ae60', fg='white', width=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Cancel", command=self.window.destroy,
                 bg='#95a5a6', fg='white', width=15).pack(side=tk.LEFT, padx=5)
    
    def insert_row(self):
        """Insert the row"""
        try:
            columns = []
            values = []
            
            for col_name, entry in self.entries.items():
                value = entry.get().strip()
                if value:
                    columns.append(col_name)
                    values.append(value)
            
            if not values:
                messagebox.showerror("Error", "At least one field required")
                return
            
            placeholders = ','.join(['?' for _ in values])
            columns_str = ','.join(columns)
            
            sql = f"INSERT INTO {self.table_name} ({columns_str}) VALUES ({placeholders})"
            
            cursor = self.connection.cursor()
            cursor.execute(sql, values)
            self.connection.commit()
            
            self.callback()
            messagebox.showinfo("Success", "Row inserted")
            self.window.destroy()
            
        except Exception as e:
            messagebox.showerror("Error", f"Cannot insert row:\n{str(e)}")

class EditRowDialog(InsertRowDialog):
    """Dialog for editing row"""
    
    def __init__(self, parent, connection, table_name, current_values, callback):
        self.current_values = current_values
        super().__init__(parent, connection, table_name, callback)
        
        self.window.title(f"Edit Row - {table_name}")
        
        # Fill current values
        for i, (col_name, entry) in enumerate(self.entries.items()):
            if i < len(current_values):
                entry.insert(0, str(current_values[i]))
    
    def insert_row(self):
        """Update the row"""
        try:
            updates = []
            values = []
            
            for col_name, entry in self.entries.items():
                value = entry.get().strip()
                updates.append(f"{col_name} = ?")
                values.append(value)
            
            # Build WHERE clause with original values
            where_parts = [f"{col[1]} = ?" for col in self.columns]
            where_clause = " AND ".join(where_parts)
            
            sql = f"UPDATE {self.table_name} SET {', '.join(updates)} WHERE {where_clause}"
            
            cursor = self.connection.cursor()
            cursor.execute(sql, values + list(self.current_values))
            self.connection.commit()
            
            self.callback()
            messagebox.showinfo("Success", "Row updated")
            self.window.destroy()
            
        except Exception as e:
            messagebox.showerror("Error", f"Cannot update row:\n{str(e)}")

class SchemaDialog:
    """Dialog showing table schema"""
    
    def __init__(self, parent, connection, table_name):
        window = tk.Toplevel(parent)
        window.title(f"Schema - {table_name}")
        window.geometry("500x400")
        
        cursor = connection.cursor()
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()
        
        # Treeview
        tree = ttk.Treeview(window, columns=('ID', 'Name', 'Type', 'NotNull', 'Default', 'PK'),
                           show='headings')
        
        tree.heading('ID', text='ID')
        tree.heading('Name', text='Name')
        tree.heading('Type', text='Type')
        tree.heading('NotNull', text='Not Null')
        tree.heading('Default', text='Default')
        tree.heading('PK', text='Primary Key')
        
        for col in columns:
            tree.insert('', tk.END, values=col)
        
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Button(window, text="Close", command=window.destroy,
                 bg='#95a5a6', fg='white').pack(pady=10)

class SQLQueryDialog:
    """Dialog for executing SQL queries"""
    
    def __init__(self, parent, connection, callback):
        self.connection = connection
        self.callback = callback
        
        self.window = tk.Toplevel(parent)
        self.window.title("SQL Query")
        self.window.geometry("700x500")
        
        # SQL input
        tk.Label(self.window, text="SQL Query:", font=('Arial', 10, 'bold')).pack(pady=5)
        
        self.sql_text = tk.Text(self.window, width=80, height=6, font=('Consolas', 10))
        self.sql_text.pack(padx=10, pady=5)
        
        # Buttons
        btn_frame = tk.Frame(self.window)
        btn_frame.pack(pady=5)
        
        tk.Button(btn_frame, text="▶ Execute", command=self.execute_query,
                 bg='#27ae60', fg='white', width=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Clear", command=lambda: self.sql_text.delete('1.0', tk.END),
                 bg='#95a5a6', fg='white', width=15).pack(side=tk.LEFT, padx=5)
        
        # Results
        tk.Label(self.window, text="Results:", font=('Arial', 10, 'bold')).pack(pady=5)
        
        result_frame = tk.Frame(self.window)
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        scrollbar = tk.Scrollbar(result_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.result_text = tk.Text(result_frame, font=('Consolas', 9),
                                   yscrollcommand=scrollbar.set)
        self.result_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.result_text.yview)
    
    def execute_query(self):
        """Execute SQL query"""
        sql = self.sql_text.get('1.0', tk.END).strip()
        
        if not sql:
            return
        
        try:
            cursor = self.connection.cursor()
            cursor.execute(sql)
            
            if sql.strip().upper().startswith('SELECT'):
                # Query - show results
                results = cursor.fetchall()
                columns = [desc[0] for desc in cursor.description]
                
                output = ' | '.join(columns) + '\n'
                output += '-' * 80 + '\n'
                
                for row in results:
                    output += ' | '.join(str(v) for v in row) + '\n'
                
                output += f"\n{len(results)} rows returned"
                
            else:
                # Modification - commit and show affected rows
                self.connection.commit()
                output = f"Query executed successfully\n{cursor.rowcount} rows affected"
                self.callback()
            
            self.result_text.delete('1.0', tk.END)
            self.result_text.insert('1.0', output)
            
        except Exception as e:
            self.result_text.delete('1.0', tk.END)
            self.result_text.insert('1.0', f"Error:\n{str(e)}")

def main():
    root = tk.Tk()
    app = DatabaseManager(root)
    root.mainloop()

if __name__ == "__main__":
    main()
