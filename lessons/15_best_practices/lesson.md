# Lesson 15: Best Practices & Packaging

## 🎯 Learning Objectives
- Apply MVC (Model-View-Controller) pattern
- Implement proper error handling
- Use configuration files
- Package applications with PyInstaller
- Follow Python and Tkinter best practices

---

## 🏗️ MVC Pattern with Tkinter

### Why MVC?

**MVC** separates concerns:
- **Model**: Data and business logic
- **View**: UI presentation
- **Controller**: Handles user input and updates

### Benefits
- **Easier testing** - Test logic without UI
- **Maintainability** - Changes don't cascade
- **Reusability** - Models can be reused
- **Collaboration** - Different developers can work on different parts

### Basic Structure

```python
# Model
class TaskModel:
    def __init__(self):
        self.tasks = []
    
    def add_task(self, task):
        self.tasks.append(task)
        return True
    
    def get_tasks(self):
        return self.tasks.copy()

# View
class TaskView:
    def __init__(self, root):
        self.root = root
        self.listbox = tk.Listbox(root)
        self.listbox.pack()
        
        self.add_button = tk.Button(root, text="Add")
        self.add_button.pack()
    
    def display_tasks(self, tasks):
        self.listbox.delete(0, tk.END)
        for task in tasks:
            self.listbox.insert(tk.END, task)

# Controller
class TaskController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        
        # Connect view to controller
        self.view.add_button.config(command=self.add_task)
    
    def add_task(self):
        task = "New Task"
        self.model.add_task(task)
        self.update_view()
    
    def update_view(self):
        tasks = self.model.get_tasks()
        self.view.display_tasks(tasks)

# Application
root = tk.Tk()
model = TaskModel()
view = TaskView(root)
controller = TaskController(model, view)
root.mainloop()
```

---

## ⚠️ Error Handling

### GUI Error Handling Best Practices

```python
import tkinter as tk
from tkinter import messagebox
import logging

# Setup logging
logging.basicConfig(
    filename='app.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def safe_operation():
    try:
        # Risky operation
        result = int(entry.get()) / int(divisor.get())
        result_label.config(text=f"Result: {result}")
        
    except ValueError:
        # User-friendly message
        messagebox.showerror("Invalid Input", 
            "Please enter valid numbers")
        logging.error("ValueError: Invalid input")
        
    except ZeroDivisionError:
        messagebox.showerror("Math Error", 
            "Cannot divide by zero")
        logging.error("ZeroDivisionError occurred")
        
    except Exception as e:
        # Catch-all for unexpected errors
        messagebox.showerror("Error", 
            f"An unexpected error occurred:\n{str(e)}")
        logging.exception("Unexpected error:")
```

### File Operations

```python
def save_file():
    try:
        with open('data.txt', 'w') as f:
            f.write(text_widget.get('1.0', tk.END))
        messagebox.showinfo("Success", "File saved!")
        
    except PermissionError:
        messagebox.showerror("Permission Denied", 
            "You don't have permission to write to this file")
            
    except IOError as e:
        messagebox.showerror("IO Error", 
            f"Could not save file:\n{str(e)}")
```

---

## ⚙️ Configuration Files

### Using JSON for Configuration

```python
import json

# config.json
{
    "window": {
        "width": 800,
        "height": 600,
        "title": "My Application"
    },
    "theme": {
        "bg_color": "#ffffff",
        "fg_color": "#000000",
        "font": ["Arial", 12]
    },
    "database": {
        "path": "data.db"
    }
}

# Load configuration
class Config:
    def __init__(self, config_file='config.json'):
        self.config_file = config_file
        self.load()
    
    def load(self):
        try:
            with open(self.config_file, 'r') as f:
                self.data = json.load(f)
        except FileNotFoundError:
            # Create default config
            self.data = self.get_defaults()
            self.save()
    
    def save(self):
        with open(self.config_file, 'w') as f:
            json.dump(self.data, f, indent=4)
    
    def get(self, *keys):
        """Get nested config value"""
        value = self.data
        for key in keys:
            value = value[key]
        return value
    
    def set(self, value, *keys):
        """Set nested config value"""
        config = self.data
        for key in keys[:-1]:
            config = config[key]
        config[keys[-1]] = value
        self.save()
    
    def get_defaults(self):
        return {
            "window": {"width": 800, "height": 600, "title": "App"},
            "theme": {"bg_color": "#ffffff", "fg_color": "#000000"}
        }

# Usage
config = Config()
width = config.get('window', 'width')
config.set(1024, 'window', 'width')
```

---

## 📦 Packaging with PyInstaller

### Installation

```bash
pip install pyinstaller
```

### Basic Usage

```bash
# Create single executable
pyinstaller --onefile my_app.py

# Create executable with custom icon
pyinstaller --onefile --icon=icon.ico my_app.py

# Create windowed app (no console)
pyinstaller --onefile --windowed my_app.py

# Include data files
pyinstaller --onefile --add-data "images:images" my_app.py
```

### Spec File (Advanced)

```python
# my_app.spec
a = Analysis(
    ['my_app.py'],
    pathex=[],
    binaries=[],
    datas=[('images', 'images'), ('config.json', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
)

pyz = PYZ(a.pure, a.zipped_data)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='MyApp',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    icon='icon.ico'
)
```

### Resource Path Helper

```python
import sys
import os

def resource_path(relative_path):
    """Get absolute path to resource, works for dev and PyInstaller"""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    
    return os.path.join(base_path, relative_path)

# Usage
image_path = resource_path('images/icon.png')
```

---

## 📝 General Best Practices

### 1. Code Organization

```python
# Good structure
class Application:
    def __init__(self, root):
        self.root = root
        self.setup_ui()
        self.setup_bindings()
    
    def setup_ui(self):
        """Initialize UI components"""
        pass
    
    def setup_bindings(self):
        """Setup event handlers"""
        pass
    
    def on_button_click(self):
        """Handle button click"""
        pass
```

### 2. Constants

```python
# Use constants for magic numbers
class Config:
    WINDOW_WIDTH = 800
    WINDOW_HEIGHT = 600
    BG_COLOR = '#f0f0f0'
    FONT_FAMILY = 'Arial'
    FONT_SIZE = 12
```

### 3. Validation

```python
def validate_email(email):
    """Validate email format"""
    import re
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate phone number"""
    import re
    pattern = r'^\d{3}-\d{3}-\d{4}$'
    return re.match(pattern, phone) is not None
```

### 4. Threading for Long Operations

```python
import threading

def long_operation():
    # Time-consuming task
    import time
    time.sleep(5)
    return "Done"

def run_async():
    progress_label.config(text="Working...")
    
    def worker():
        result = long_operation()
        # Update UI in main thread
        root.after(0, lambda: on_complete(result))
    
    thread = threading.Thread(target=worker, daemon=True)
    thread.start()

def on_complete(result):
    progress_label.config(text=result)
```

### 5. Clean Exit

```python
def on_closing():
    """Handle window close event"""
    if messagebox.askokcancel("Quit", "Do you want to quit?"):
        # Save data
        save_settings()
        # Close database connections
        db.close()
        # Destroy window
        root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)
```

---

## 🎨 UI/UX Best Practices

1. **Consistent Layout** - Use same padding/spacing throughout
2. **Keyboard Shortcuts** - Provide shortcuts for common actions
3. **Visual Feedback** - Show when operations are in progress
4. **Tooltips** - Add helpful tooltips to buttons/fields
5. **Confirmation Dialogs** - Ask before destructive operations
6. **Status Bar** - Show current state/helpful info
7. **Responsive Design** - Handle window resizing gracefully

---

## 📚 Documentation

```python
def calculate_total(items, tax_rate=0.08):
    """
    Calculate total price including tax.
    
    Args:
        items (list): List of item prices
        tax_rate (float): Tax rate (default 8%)
    
    Returns:
        float: Total price with tax
    
    Example:
        >>> calculate_total([10, 20, 30], 0.1)
        66.0
    """
    subtotal = sum(items)
    return subtotal * (1 + tax_rate)
```

---

**Files in this lesson**:
- `01_mvc_pattern.py` - Complete MVC example
- `02_error_handling.py` - Comprehensive error handling
- `03_config_files.py` - Configuration management
- `04_packaging.py` - PyInstaller packaging demo
