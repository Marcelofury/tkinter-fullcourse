# Lesson 7: Menus and Toolbars

## What are Menus?

**Menus** provide a structured way to organize commands and actions in your application. They're essential for professional desktop applications.

## Types of Menus

1. **Menu Bar** - Top-level menu (File, Edit, View)
2. **Dropdown Menus** - Submenus under menu bar
3. **Context Menus** - Right-click popup menus
4. **Cascading Menus** - Nested submenus

## Creating a Menu Bar

```python
import tkinter as tk

root = tk.Tk()

# Create menu bar
menubar = tk.Menu(root)
root.config(menu=menubar)

# Create File menu
file_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="File", menu=file_menu)

# Add menu items
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

root.mainloop()
```

## Menu Methods

### add_command()
Adds a clickable menu item:
```python
menu.add_command(
    label="Save",           # Text displayed
    command=save_function,  # Function to call
    accelerator="Ctrl+S",   # Keyboard shortcut display
    underline=0,            # Underline character (S)
    state=tk.NORMAL         # NORMAL, DISABLED, ACTIVE
)
```

### add_separator()
Adds a visual separator line:
```python
menu.add_separator()
```

### add_cascade()
Adds a submenu:
```python
submenu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Recent Files", menu=submenu)
```

### add_checkbutton()
Adds a checkable menu item:
```python
show_toolbar = tk.BooleanVar(value=True)
menu.add_checkbutton(
    label="Show Toolbar",
    variable=show_toolbar,
    command=toggle_toolbar
)
```

### add_radiobutton()
Adds radio button menu items:
```python
theme = tk.StringVar(value="light")
menu.add_radiobutton(label="Light Theme", variable=theme, value="light")
menu.add_radiobutton(label="Dark Theme", variable=theme, value="dark")
```

## Keyboard Shortcuts

Display shortcuts (cosmetic):
```python
file_menu.add_command(label="Save", accelerator="Ctrl+S", command=save)
```

Actually bind the shortcut:
```python
root.bind("<Control-s>", lambda e: save())
```

## Context Menus (Right-Click)

```python
def show_context_menu(event):
    context_menu.post(event.x_root, event.y_root)

# Create context menu
context_menu = tk.Menu(root, tearoff=0)
context_menu.add_command(label="Cut", command=cut)
context_menu.add_command(label="Copy", command=copy)
context_menu.add_command(label="Paste", command=paste)

# Bind right-click
widget.bind("<Button-3>", show_context_menu)
```

## Menu Icons (Platform-Specific)

Not all platforms support menu icons reliably, but you can try:
```python
# Limited support - may not work on all platforms
menu.add_command(label="Open", image=icon_image, compound=tk.LEFT)
```

## Toolbars

Toolbars provide quick access to common actions:

```python
toolbar = tk.Frame(root, bg="lightgray", height=40)
toolbar.pack(side=tk.TOP, fill=tk.X)

# Add toolbar buttons
tk.Button(toolbar, text="New", relief=tk.FLAT, command=new_file).pack(side=tk.LEFT, padx=2)
tk.Button(toolbar, text="Open", relief=tk.FLAT, command=open_file).pack(side=tk.LEFT, padx=2)
tk.Button(toolbar, text="Save", relief=tk.FLAT, command=save_file).pack(side=tk.LEFT, padx=2)
```

## Toolbar with Icons

```python
from PIL import Image, ImageTk

# Load icons
new_icon = ImageTk.PhotoImage(Image.open("new.png").resize((24, 24)))
open_icon = ImageTk.PhotoImage(Image.open("open.png").resize((24, 24)))

# Create toolbar buttons with icons
tk.Button(toolbar, image=new_icon, relief=tk.FLAT, command=new_file).pack(side=tk.LEFT)
tk.Button(toolbar, image=open_icon, relief=tk.FLAT, command=open_file).pack(side=tk.LEFT)

# Keep references to prevent garbage collection
toolbar.new_icon = new_icon
toolbar.open_icon = open_icon
```

## Complete Menu Example

```python
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Menu Example")
root.geometry("600x400")

# Menu bar
menubar = tk.Menu(root)
root.config(menu=menubar)

# File menu
file_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", accelerator="Ctrl+N", 
                     command=lambda: messagebox.showinfo("File", "New"))
file_menu.add_command(label="Open", accelerator="Ctrl+O",
                     command=lambda: messagebox.showinfo("File", "Open"))
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

# Edit menu
edit_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Edit", menu=edit_menu)
edit_menu.add_command(label="Cut", accelerator="Ctrl+X")
edit_menu.add_command(label="Copy", accelerator="Ctrl+C")
edit_menu.add_command(label="Paste", accelerator="Ctrl+V")

# View menu with checkbuttons
view_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="View", menu=view_menu)

show_toolbar = tk.BooleanVar(value=True)
show_statusbar = tk.BooleanVar(value=True)

view_menu.add_checkbutton(label="Show Toolbar", variable=show_toolbar)
view_menu.add_checkbutton(label="Show Status Bar", variable=show_statusbar)

root.mainloop()
```

## Best Practices

✅ **Standard menus** - Use File, Edit, View, Help convention  
✅ **Keyboard shortcuts** - Add common shortcuts (Ctrl+S, Ctrl+O)  
✅ **Separators** - Group related items  
✅ **Consistent naming** - Use standard action names  
✅ **Disable unavailable** - Disable items when not applicable  
✅ **Tooltips** - Add helpful descriptions  

## Common Menu Patterns

### File Menu
- New (Ctrl+N)
- Open (Ctrl+O)
- Save (Ctrl+S)
- Save As (Ctrl+Shift+S)
- ---
- Exit (Alt+F4)

### Edit Menu
- Undo (Ctrl+Z)
- Redo (Ctrl+Y)
- ---
- Cut (Ctrl+X)
- Copy (Ctrl+C)
- Paste (Ctrl+V)
- ---
- Select All (Ctrl+A)

### View Menu
- Zoom In (Ctrl++)
- Zoom Out (Ctrl+-)
- Reset Zoom
- ---
- Show Toolbar (checkbox)
- Full Screen (F11)

### Help Menu
- Documentation
- About
- Check for Updates

## Exercise

Create a text editor with:
1. Complete menu bar (File, Edit, View, Help)
2. Toolbar with common actions
3. Context menu for text area
4. Working keyboard shortcuts

Check `07_exercise.py`!

## Key Takeaways

✅ Menus organize commands hierarchically  
✅ Use `add_cascade()` for submenus  
✅ `tearoff=0` removes the dashed line  
✅ Context menus use `.post()` method  
✅ Toolbars provide quick visual access  

---

**Next Lesson**: Dialogs & Message Boxes →
