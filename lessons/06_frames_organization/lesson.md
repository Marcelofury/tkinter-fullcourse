# Lesson 6: Frames and Layout Organization

## What are Frames?

**Frames** are container widgets that hold other widgets. They help organize complex GUIs into logical sections.

Think of frames as invisible boxes that group related widgets together.

## Why Use Frames?

✅ **Organization** - Group related widgets  
✅ **Nested layouts** - Mix Pack, Grid in different frames  
✅ **Reusability** - Create widget groups once  
✅ **Styling** - Apply styles to widget groups  
✅ **Modularity** - Build complex UIs step by step  

## Basic Frame Usage

```python
import tkinter as tk

root = tk.Tk()

# Create a frame
frame = tk.Frame(root, bg="lightblue", relief=tk.RAISED, borderwidth=2)
frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Add widgets to the frame
tk.Label(frame, text="Inside Frame", bg="lightblue").pack()
tk.Button(frame, text="Button").pack()

root.mainloop()
```

## Frame Types

### 1. Basic Frame
```python
frame = tk.Frame(root, bg="white", relief=tk.RAISED, borderwidth=2)
```

### 2. LabelFrame (Frame with Title)
```python
frame = tk.LabelFrame(root, text="Settings", padx=10, pady=10)
```

### 3. TTK Frame (Styled)
```python
from tkinter import ttk
frame = ttk.Frame(root, padding=10)
```

## Frame Options

```python
frame = tk.Frame(
    root,
    bg="white",           # Background color
    width=300,            # Width in pixels
    height=200,           # Height in pixels
    relief=tk.RAISED,     # Border style
    borderwidth=3,        # Border width
    cursor="hand2",       # Mouse cursor
    highlightbackground="blue",  # Highlight color
    highlightthickness=2  # Highlight width
)
```

## Nested Layouts

Frames allow mixing geometry managers:

```python
# Main layout with Pack
top_frame = tk.Frame(root)
top_frame.pack(side=tk.TOP, fill=tk.X)

bottom_frame = tk.Frame(root)
bottom_frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)

# Inside top_frame, use Grid
tk.Label(top_frame, text="Name:").grid(row=0, column=0)
tk.Entry(top_frame).grid(row=0, column=1)

# Inside bottom_frame, use Pack
tk.Button(bottom_frame, text="Submit").pack()
```

## Common Layout Patterns

### 1. Sidebar Layout
```python
# Left sidebar
sidebar = tk.Frame(root, bg="gray20", width=200)
sidebar.pack(side=tk.LEFT, fill=tk.Y)

# Main content
content = tk.Frame(root, bg="white")
content.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
```

### 2. Top Toolbar + Content
```python
# Toolbar
toolbar = tk.Frame(root, bg="lightgray", height=50)
toolbar.pack(side=tk.TOP, fill=tk.X)

# Content area
content = tk.Frame(root, bg="white")
content.pack(fill=tk.BOTH, expand=True)
```

### 3. Three-Column Layout
```python
left = tk.Frame(root, bg="lightblue", width=150)
left.pack(side=tk.LEFT, fill=tk.Y)

center = tk.Frame(root, bg="white")
center.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

right = tk.Frame(root, bg="lightgreen", width=150)
right.pack(side=tk.RIGHT, fill=tk.Y)
```

### 4. Grid-Based Dashboard
```python
for row in range(2):
    for col in range(3):
        frame = tk.LabelFrame(root, text=f"Widget {row},{col}")
        frame.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
        
# Make responsive
for i in range(2):
    root.rowconfigure(i, weight=1)
for i in range(3):
    root.columnconfigure(i, weight=1)
```

## Scrollable Frames

For content larger than the window:

```python
from tkinter import ttk

# Create canvas with scrollbar
canvas = tk.Canvas(root)
scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

# Pack everything
canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Add content to scrollable_frame
for i in range(50):
    tk.Label(scrollable_frame, text=f"Item {i}").pack()
```

## Frame Best Practices

✅ **Logical grouping** - Group related widgets  
✅ **Consistent padding** - Use same padding values  
✅ **Propagate control** - Use `pack_propagate(False)` when needed  
✅ **Naming** - Use descriptive frame names  
✅ **Hierarchy** - Keep nesting reasonable (max 3-4 levels)  

## Common Mistakes

❌ **Too much nesting** - Keep it simple  
❌ **Mixing managers** - Don't mix in same parent  
❌ **Forgetting expansion** - Use `expand=True` with `fill`  
❌ **No padding** - Always add some spacing  

## Frame Methods

```python
frame.pack_forget()      # Hide frame (pack)
frame.grid_forget()      # Hide frame (grid)
frame.destroy()          # Remove frame completely
frame.pack()             # Show frame again

frame.winfo_children()   # Get all child widgets
frame.winfo_width()      # Get current width
frame.winfo_height()     # Get current height
```

## Exercise

Create a multi-section application with:
1. Top toolbar with buttons
2. Left sidebar with navigation
3. Main content area
4. Bottom status bar

Use frames to organize everything!

Check `06_exercise.py`!

## Key Takeaways

✅ Frames organize complex layouts  
✅ LabelFrame adds titles to frames  
✅ Frames allow mixing geometry managers  
✅ Use frames for modular, maintainable code  
✅ Common patterns: sidebar, toolbar, grid layouts  

---

**Next Lesson**: Menus & Toolbars →
