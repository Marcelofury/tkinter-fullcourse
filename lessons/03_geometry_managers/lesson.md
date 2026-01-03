# Lesson 3: Geometry Managers

## What are Geometry Managers?

**Geometry managers** control how widgets are positioned and sized in the window. Tkinter has three geometry managers:

1. **Pack** - Simple, automatic layout
2. **Grid** - Table-like layout with rows and columns
3. **Place** - Absolute positioning with coordinates

⚠️ **Important**: Never mix geometry managers in the same parent container!

## 1. Pack Geometry Manager

The simplest manager - stacks widgets vertically or horizontally.

### Basic Usage
```python
widget.pack()  # Default: top to bottom
widget.pack(side=tk.TOP)     # Stack from top
widget.pack(side=tk.BOTTOM)  # Stack from bottom
widget.pack(side=tk.LEFT)    # Stack from left
widget.pack(side=tk.RIGHT)   # Stack from right
```

### Pack Options
```python
widget.pack(
    side=tk.TOP,        # Which side to pack against
    fill=tk.BOTH,       # Fill available space (NONE, X, Y, BOTH)
    expand=True,        # Expand to fill extra space
    padx=10,           # External padding horizontal
    pady=5,            # External padding vertical
    ipadx=5,           # Internal padding horizontal
    ipady=3,           # Internal padding vertical
    anchor=tk.CENTER   # Anchor point (N, S, E, W, CENTER, etc.)
)
```

### When to Use Pack
- Simple layouts
- Stacking widgets in one direction
- Quick prototyping

## 2. Grid Geometry Manager

Arranges widgets in a table with rows and columns.

### Basic Usage
```python
widget.grid(row=0, column=0)  # Top-left cell
widget.grid(row=0, column=1)  # Same row, next column
widget.grid(row=1, column=0)  # Next row, first column
```

### Grid Options
```python
widget.grid(
    row=0,              # Row number (0-indexed)
    column=0,           # Column number (0-indexed)
    rowspan=1,          # Span multiple rows
    columnspan=2,       # Span multiple columns
    sticky="nsew",      # Stick to sides (N, S, E, W, or combinations)
    padx=5,            # External padding horizontal
    pady=5,            # External padding vertical
    ipadx=3,           # Internal padding horizontal
    ipady=3            # Internal padding vertical
)
```

### Column and Row Configuration
```python
root.columnconfigure(0, weight=1)  # Column 0 takes available space
root.rowconfigure(1, weight=2)     # Row 1 takes 2x weight
root.columnconfigure(0, minsize=100)  # Minimum column width
```

### When to Use Grid
- Form layouts (labels + entry fields)
- Calculator layouts
- Complex, organized layouts
- When you need precise row/column control

## 3. Place Geometry Manager

Absolute positioning using exact coordinates or relative positioning.

### Basic Usage
```python
widget.place(x=50, y=100)  # Absolute position
widget.place(relx=0.5, rely=0.5, anchor=tk.CENTER)  # Relative position
```

### Place Options
```python
widget.place(
    x=100,              # Absolute x position
    y=50,               # Absolute y position
    relx=0.5,           # Relative x (0.0 to 1.0)
    rely=0.5,           # Relative y (0.0 to 1.0)
    width=200,          # Absolute width
    height=100,         # Absolute height
    relwidth=0.8,       # Relative width (0.0 to 1.0)
    relheight=0.5,      # Relative height (0.0 to 1.0)
    anchor=tk.CENTER    # Anchor point
)
```

### When to Use Place
- Exact positioning needed
- Overlapping widgets
- Game or graphics applications
- Custom layouts not suited for pack/grid

## Comparison

| Feature | Pack | Grid | Place |
|---------|------|------|-------|
| Ease of Use | ⭐⭐⭐ | ⭐⭐ | ⭐ |
| Flexibility | ⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| Responsiveness | ⭐⭐⭐ | ⭐⭐⭐ | ⭐ |
| Best For | Simple stacking | Forms, tables | Custom, absolute |

## Best Practices

✅ Use **Grid** for most applications (forms, layouts)  
✅ Use **Pack** for simple, linear layouts  
✅ Use **Place** only when necessary (absolute positioning)  
✅ Never mix managers in same parent  
✅ Use frames to organize complex layouts  

## Exercise

Create a calculator layout using Grid with:
- 4x4 grid of buttons (numbers 0-9, +, -, *, /)
- Display entry at the top spanning all columns

Check `03_exercise.py`!

## Key Takeaways

✅ Pack stacks widgets in one direction  
✅ Grid organizes in rows and columns  
✅ Place uses absolute/relative coordinates  
✅ Grid is best for most applications  
✅ Never mix managers in the same parent  

---

**Next Lesson**: Events & Bindings →
