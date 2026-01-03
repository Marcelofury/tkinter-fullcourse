# Lesson 8: Dialogs and Message Boxes

## What are Dialogs?

**Dialogs** are pop-up windows that interact with users - getting input, showing messages, or selecting files.

## Message Boxes

Built-in dialogs for common interactions:

### 1. Information Dialog
```python
from tkinter import messagebox

messagebox.showinfo("Title", "This is an information message")
```

### 2. Warning Dialog
```python
messagebox.showwarning("Warning", "This is a warning!")
```

### 3. Error Dialog
```python
messagebox.showerror("Error", "An error occurred!")
```

### 4. Yes/No Question
```python
result = messagebox.askyesno("Question", "Do you want to continue?")
if result:
    print("User clicked Yes")
else:
    print("User clicked No")
```

### 5. OK/Cancel Question
```python
result = messagebox.askokcancel("Confirm", "Proceed with this action?")
```

### 6. Retry/Cancel Question
```python
result = messagebox.askretrycancel("Failed", "Operation failed. Retry?")
```

### 7. Yes/No/Cancel Question
```python
result = messagebox.askyesnocancel("Save", "Save changes before closing?")
# Returns: True (Yes), False (No), None (Cancel)
```

## File Dialogs

For opening and saving files:

```python
from tkinter import filedialog

# Open file dialog
filename = filedialog.askopenfilename(
    title="Select a file",
    filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
)

# Save file dialog
filename = filedialog.asksaveasfilename(
    title="Save file",
    defaultextension=".txt",
    filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
)

# Open multiple files
filenames = filedialog.askopenfilenames()

# Select directory
directory = filedialog.askdirectory(title="Select folder")
```

### File Dialog Options

```python
filename = filedialog.askopenfilename(
    initialdir="/home/user",        # Starting directory
    title="Choose file",            # Dialog title
    filetypes=[                     # File type filters
        ("Text files", "*.txt"),
        ("Python files", "*.py"),
        ("All files", "*.*")
    ],
    defaultextension=".txt",        # Default extension
    multiple=False                  # Single or multiple selection
)
```

## Color Chooser

Select colors:

```python
from tkinter import colorchooser

color = colorchooser.askcolor(
    title="Choose color",
    initialcolor="#FF0000"  # Starting color
)

if color[1]:  # color is ((r,g,b), "#hex")
    print(f"Selected: {color[1]}")
    widget.config(bg=color[1])
```

## Custom Dialogs

Create your own dialogs using Toplevel:

```python
def show_custom_dialog():
    dialog = tk.Toplevel(root)
    dialog.title("Custom Dialog")
    dialog.geometry("300x200")
    
    # Make modal (block main window)
    dialog.transient(root)
    dialog.grab_set()
    
    tk.Label(dialog, text="Enter your name:", font=("Arial", 12)).pack(pady=20)
    
    entry = tk.Entry(dialog, font=("Arial", 11))
    entry.pack(pady=10)
    entry.focus()
    
    def on_ok():
        name = entry.get()
        messagebox.showinfo("Result", f"Hello, {name}!")
        dialog.destroy()
    
    def on_cancel():
        dialog.destroy()
    
    btn_frame = tk.Frame(dialog)
    btn_frame.pack(pady=20)
    
    tk.Button(btn_frame, text="OK", command=on_ok, width=10).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="Cancel", command=on_cancel, width=10).pack(side=tk.LEFT, padx=5)
    
    # Wait for dialog to close
    dialog.wait_window()
```

## Simple Input Dialog

```python
from tkinter import simpledialog

# Get string input
name = simpledialog.askstring("Input", "Enter your name:")

# Get integer input
age = simpledialog.askinteger("Input", "Enter your age:", minvalue=0, maxvalue=120)

# Get float input
price = simpledialog.askfloat("Input", "Enter price:", minvalue=0.0)
```

## Progress Dialog

Custom progress dialog:

```python
import time
from tkinter import ttk

def show_progress():
    progress_window = tk.Toplevel(root)
    progress_window.title("Processing...")
    progress_window.geometry("300x100")
    progress_window.transient(root)
    progress_window.grab_set()
    
    tk.Label(progress_window, text="Processing files...").pack(pady=10)
    
    progress = ttk.Progressbar(progress_window, length=250, mode='determinate')
    progress.pack(pady=10)
    
    for i in range(101):
        progress['value'] = i
        progress_window.update()
        time.sleep(0.02)  # Simulate work
    
    progress_window.destroy()
    messagebox.showinfo("Complete", "Processing finished!")
```

## Dialog Best Practices

✅ **Clear messages** - Be specific and concise  
✅ **Appropriate type** - Use correct messagebox type  
✅ **Default button** - Set sensible default  
✅ **Modal when needed** - Use `grab_set()` for important dialogs  
✅ **Validate input** - Check user input before accepting  
✅ **Handle cancel** - Always handle cancel button  

## Common Patterns

### Confirm before delete
```python
if messagebox.askyesno("Confirm", "Delete this item?"):
    delete_item()
```

### Save before exit
```python
def on_closing():
    if text_modified:
        result = messagebox.askyesnocancel("Save", "Save changes?")
        if result is True:  # Yes
            save_file()
            root.destroy()
        elif result is False:  # No
            root.destroy()
        # Cancel: do nothing
    else:
        root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)
```

### Load file with error handling
```python
filename = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
if filename:
    try:
        with open(filename, 'r') as f:
            content = f.read()
        messagebox.showinfo("Success", "File loaded!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load file:\\n{str(e)}")
```

## Exercise

Create a settings dialog that:
1. Opens as a custom dialog
2. Has multiple input fields
3. Uses file dialog for path selection
4. Uses color chooser for theme colors
5. Validates input before closing
6. Returns settings to main app

Check `08_exercise.py`!

## Key Takeaways

✅ Use messageboxes for simple user communication  
✅ File dialogs handle file/folder selection  
✅ Create custom dialogs with Toplevel  
✅ Use `grab_set()` for modal dialogs  
✅ Always validate user input  

---

**Next Lesson**: Canvas & Drawing →
