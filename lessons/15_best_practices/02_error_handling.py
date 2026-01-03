"""
Lesson 15.2: Error Handling
Comprehensive error handling for GUI applications
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import logging
import traceback
from datetime import datetime
import os

# Setup logging
logging.basicConfig(
    filename='app_errors.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# =============================================================================
# EXAMPLE 1: Input Validation & Error Messages
# =============================================================================

class ValidationExample:
    def __init__(self, root):
        self.root = root
        root.title("Example 1: Input Validation")
        root.geometry("500x450")
        root.config(bg='white')
        
        tk.Label(root, text="Input Validation Examples", font=('Arial', 16, 'bold'),
                bg='white').pack(pady=20)
        
        # Form frame
        form = tk.Frame(root, bg='white')
        form.pack(pady=20, padx=40, fill=tk.BOTH)
        
        # Name
        tk.Label(form, text="Name:", bg='white', font=('Arial', 10)).grid(
            row=0, column=0, sticky='w', pady=5)
        self.name_entry = tk.Entry(form, width=30, font=('Arial', 10))
        self.name_entry.grid(row=0, column=1, pady=5, padx=10)
        
        # Email
        tk.Label(form, text="Email:", bg='white', font=('Arial', 10)).grid(
            row=1, column=0, sticky='w', pady=5)
        self.email_entry = tk.Entry(form, width=30, font=('Arial', 10))
        self.email_entry.grid(row=1, column=1, pady=5, padx=10)
        
        # Age
        tk.Label(form, text="Age:", bg='white', font=('Arial', 10)).grid(
            row=2, column=0, sticky='w', pady=5)
        self.age_entry = tk.Entry(form, width=30, font=('Arial', 10))
        self.age_entry.grid(row=2, column=1, pady=5, padx=10)
        
        # Phone
        tk.Label(form, text="Phone:", bg='white', font=('Arial', 10)).grid(
            row=3, column=0, sticky='w', pady=5)
        self.phone_entry = tk.Entry(form, width=30, font=('Arial', 10))
        self.phone_entry.grid(row=3, column=1, pady=5, padx=10)
        tk.Label(form, text="Format: XXX-XXX-XXXX", bg='white',
                font=('Arial', 8, 'italic'), fg='gray').grid(row=3, column=2, sticky='w')
        
        # Password
        tk.Label(form, text="Password:", bg='white', font=('Arial', 10)).grid(
            row=4, column=0, sticky='w', pady=5)
        self.password_entry = tk.Entry(form, width=30, font=('Arial', 10), show='*')
        self.password_entry.grid(row=4, column=1, pady=5, padx=10)
        
        # Buttons
        btn_frame = tk.Frame(root, bg='white')
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="✓ Validate All", command=self.validate_all,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                 width=15, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Clear", command=self.clear_fields,
                 bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'),
                 width=15, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        # Status
        self.status = tk.Label(root, text="", bg='white', font=('Arial', 10),
                              fg='green')
        self.status.pack()
    
    def validate_name(self, name):
        """Validate name field"""
        if not name or len(name.strip()) < 2:
            raise ValueError("Name must be at least 2 characters long")
        if not name.replace(' ', '').isalpha():
            raise ValueError("Name must contain only letters")
        return name.strip()
    
    def validate_email(self, email):
        """Validate email format"""
        import re
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(pattern, email):
            raise ValueError("Invalid email format (example@domain.com)")
        return email.lower()
    
    def validate_age(self, age):
        """Validate age"""
        try:
            age_int = int(age)
            if age_int < 0 or age_int > 150:
                raise ValueError("Age must be between 0 and 150")
            return age_int
        except ValueError:
            raise ValueError("Age must be a valid number")
    
    def validate_phone(self, phone):
        """Validate phone number"""
        import re
        # Remove spaces and dashes
        cleaned = phone.replace(' ', '').replace('-', '')
        
        if not cleaned.isdigit():
            raise ValueError("Phone must contain only numbers")
        
        if len(cleaned) != 10:
            raise ValueError("Phone must be 10 digits (XXX-XXX-XXXX)")
        
        # Format as XXX-XXX-XXXX
        return f"{cleaned[:3]}-{cleaned[3:6]}-{cleaned[6:]}"
    
    def validate_password(self, password):
        """Validate password strength"""
        if len(password) < 8:
            raise ValueError("Password must be at least 8 characters")
        
        if not any(c.isupper() for c in password):
            raise ValueError("Password must contain at least one uppercase letter")
        
        if not any(c.islower() for c in password):
            raise ValueError("Password must contain at least one lowercase letter")
        
        if not any(c.isdigit() for c in password):
            raise ValueError("Password must contain at least one number")
        
        return password
    
    def validate_all(self):
        """Validate all fields"""
        errors = []
        
        try:
            name = self.validate_name(self.name_entry.get())
        except ValueError as e:
            errors.append(f"Name: {str(e)}")
        
        try:
            email = self.validate_email(self.email_entry.get())
        except ValueError as e:
            errors.append(f"Email: {str(e)}")
        
        try:
            age = self.validate_age(self.age_entry.get())
        except ValueError as e:
            errors.append(f"Age: {str(e)}")
        
        try:
            phone = self.validate_phone(self.phone_entry.get())
        except ValueError as e:
            errors.append(f"Phone: {str(e)}")
        
        try:
            password = self.validate_password(self.password_entry.get())
        except ValueError as e:
            errors.append(f"Password: {str(e)}")
        
        if errors:
            error_msg = "Validation Errors:\n\n" + "\n".join(f"• {e}" for e in errors)
            messagebox.showerror("Validation Failed", error_msg)
            self.status.config(text="❌ Validation failed", fg='red')
        else:
            messagebox.showinfo("Success", "All fields are valid!")
            self.status.config(text="✓ All fields valid", fg='green')
            logging.info("Form validation successful")
    
    def clear_fields(self):
        self.name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.status.config(text="")

# =============================================================================
# EXAMPLE 2: File Operation Error Handling
# =============================================================================

class FileErrorExample:
    def __init__(self, root):
        self.root = root
        root.title("Example 2: File Error Handling")
        root.geometry("500x400")
        root.config(bg='white')
        
        tk.Label(root, text="File Operation Error Handling", 
                font=('Arial', 16, 'bold'), bg='white').pack(pady=20)
        
        # Text widget
        text_frame = tk.Frame(root, bg='white')
        text_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text = tk.Text(text_frame, width=50, height=10, 
                           yscrollcommand=scrollbar.set, font=('Consolas', 10))
        self.text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text.yview)
        
        # Buttons
        btn_frame = tk.Frame(root, bg='white')
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Open File", command=self.open_file,
                 bg='#3498db', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Save File", command=self.save_file,
                 bg='#27ae60', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Save As", command=self.save_as,
                 bg='#f39c12', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        
        self.current_file = None
        
        # Status
        self.status = tk.Label(root, text="No file loaded", bg='white',
                              font=('Arial', 9), fg='gray')
        self.status.pack()
    
    def open_file(self):
        """Open file with error handling"""
        try:
            filename = filedialog.askopenfilename(
                title="Open File",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
            )
            
            if not filename:
                return  # User cancelled
            
            # Check if file exists
            if not os.path.exists(filename):
                raise FileNotFoundError(f"File not found: {filename}")
            
            # Check if we have read permission
            if not os.access(filename, os.R_OK):
                raise PermissionError(f"No read permission for: {filename}")
            
            # Try to read file
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Update text widget
            self.text.delete('1.0', tk.END)
            self.text.insert('1.0', content)
            
            self.current_file = filename
            self.status.config(text=f"Loaded: {os.path.basename(filename)}", fg='green')
            logging.info(f"Successfully opened file: {filename}")
            
        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
            logging.error(f"FileNotFoundError: {e}")
            
        except PermissionError as e:
            messagebox.showerror("Permission Denied", 
                "You don't have permission to read this file.")
            logging.error(f"PermissionError: {e}")
            
        except UnicodeDecodeError:
            messagebox.showerror("Encoding Error",
                "Cannot decode file. It may be a binary file or use unsupported encoding.")
            logging.error("UnicodeDecodeError when opening file")
            
        except Exception as e:
            messagebox.showerror("Unexpected Error",
                f"An unexpected error occurred:\n{str(e)}")
            logging.exception("Unexpected error opening file:")
    
    def save_file(self):
        """Save file with error handling"""
        if not self.current_file:
            self.save_as()
            return
        
        try:
            content = self.text.get('1.0', tk.END)
            
            # Check write permission
            if not os.access(os.path.dirname(self.current_file) or '.', os.W_OK):
                raise PermissionError("No write permission for directory")
            
            # Save file
            with open(self.current_file, 'w', encoding='utf-8') as f:
                f.write(content)
            
            self.status.config(text=f"Saved: {os.path.basename(self.current_file)}", 
                             fg='green')
            messagebox.showinfo("Success", "File saved successfully!")
            logging.info(f"Successfully saved file: {self.current_file}")
            
        except PermissionError:
            messagebox.showerror("Permission Denied",
                "You don't have permission to write to this file.")
            logging.error("PermissionError when saving file")
            
        except IOError as e:
            messagebox.showerror("IO Error",
                f"Could not save file:\n{str(e)}")
            logging.error(f"IOError: {e}")
            
        except Exception as e:
            messagebox.showerror("Error",
                f"An unexpected error occurred:\n{str(e)}")
            logging.exception("Unexpected error saving file:")
    
    def save_as(self):
        """Save as new file"""
        try:
            filename = filedialog.asksaveasfilename(
                title="Save As",
                defaultextension=".txt",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
            )
            
            if not filename:
                return
            
            self.current_file = filename
            self.save_file()
            
        except Exception as e:
            messagebox.showerror("Error", f"Could not save file:\n{str(e)}")
            logging.exception("Error in save_as:")

# =============================================================================
# EXAMPLE 3: Exception Logging
# =============================================================================

class ExceptionLoggerExample:
    def __init__(self, root):
        self.root = root
        root.title("Example 3: Exception Logging")
        root.geometry("500x450")
        root.config(bg='white')
        
        tk.Label(root, text="Exception Logging Demo",
                font=('Arial', 16, 'bold'), bg='white').pack(pady=20)
        
        # Trigger errors
        tk.Label(root, text="Trigger different types of errors:",
                bg='white', font=('Arial', 10)).pack(pady=10)
        
        btn_frame = tk.Frame(root, bg='white')
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Division by Zero", 
                 command=lambda: self.safe_execute(self.division_error),
                 bg='#e74c3c', fg='white', width=20).grid(row=0, column=0, padx=5, pady=5)
        
        tk.Button(btn_frame, text="Type Error",
                 command=lambda: self.safe_execute(self.type_error),
                 bg='#e67e22', fg='white', width=20).grid(row=0, column=1, padx=5, pady=5)
        
        tk.Button(btn_frame, text="Index Error",
                 command=lambda: self.safe_execute(self.index_error),
                 bg='#f39c12', fg='white', width=20).grid(row=1, column=0, padx=5, pady=5)
        
        tk.Button(btn_frame, text="Key Error",
                 command=lambda: self.safe_execute(self.key_error),
                 bg='#9b59b6', fg='white', width=20).grid(row=1, column=1, padx=5, pady=5)
        
        # Log display
        tk.Label(root, text="Error Log:", bg='white',
                font=('Arial', 10, 'bold')).pack(pady=5)
        
        log_frame = tk.Frame(root, bg='white')
        log_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(log_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.log_text = tk.Text(log_frame, height=10, yscrollcommand=scrollbar.set,
                               font=('Consolas', 9), bg='#2c3e50', fg='#ecf0f1')
        self.log_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.log_text.yview)
        
        tk.Button(root, text="View Log File", command=self.view_log_file,
                 bg='#3498db', fg='white').pack(pady=5)
    
    def safe_execute(self, func):
        """Execute function with error handling and logging"""
        try:
            func()
            
        except ZeroDivisionError as e:
            self.handle_error("Division by Zero", e)
            
        except TypeError as e:
            self.handle_error("Type Error", e)
            
        except IndexError as e:
            self.handle_error("Index Error", e)
            
        except KeyError as e:
            self.handle_error("Key Error", e)
            
        except Exception as e:
            self.handle_error("Unexpected Error", e)
    
    def handle_error(self, error_type, exception):
        """Handle and log error"""
        # Get traceback
        tb = traceback.format_exc()
        
        # Log to file
        logging.error(f"{error_type}: {str(exception)}\n{tb}")
        
        # Show to user
        messagebox.showerror(error_type, str(exception))
        
        # Display in log widget
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {error_type}: {str(exception)}\n"
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
    
    def division_error(self):
        result = 10 / 0
    
    def type_error(self):
        result = "string" + 5
    
    def index_error(self):
        list_data = [1, 2, 3]
        value = list_data[10]
    
    def key_error(self):
        dict_data = {'a': 1, 'b': 2}
        value = dict_data['z']
    
    def view_log_file(self):
        """Open log file"""
        try:
            if os.path.exists('app_errors.log'):
                os.system('notepad app_errors.log' if os.name == 'nt' else 'xdg-open app_errors.log')
            else:
                messagebox.showinfo("Info", "No log file exists yet")
        except Exception as e:
            messagebox.showerror("Error", f"Cannot open log file:\n{str(e)}")

# =============================================================================
# MAIN MENU
# =============================================================================

def main():
    root = tk.Tk()
    root.title("Lesson 15.2: Error Handling")
    root.geometry("500x450")
    root.config(bg='white')
    
    tk.Label(root, text="Error Handling Examples", font=('Arial', 20, 'bold'),
             bg='white').pack(pady=30)
    
    def open_example(example_class):
        window = tk.Toplevel(root)
        example_class(window)
    
    examples = [
        ("Input Validation", ValidationExample, "Form validation with error messages"),
        ("File Operations", FileErrorExample, "File I/O error handling"),
        ("Exception Logging", ExceptionLoggerExample, "Logging errors to file")
    ]
    
    for title, example_class, description in examples:
        frame = tk.Frame(root, bg='white')
        frame.pack(fill=tk.X, padx=40, pady=10)
        
        btn = tk.Button(frame, text=title,
                       command=lambda cls=example_class: open_example(cls),
                       bg='#e74c3c', fg='white', font=('Arial', 11, 'bold'),
                       cursor='hand2', width=25, anchor='w', pady=8)
        btn.pack(fill=tk.X)
        
        tk.Label(frame, text=description, bg='white', fg='grey',
                font=('Arial', 9, 'italic')).pack(anchor='w', padx=10)
    
    root.mainloop()

if __name__ == "__main__":
    main()
