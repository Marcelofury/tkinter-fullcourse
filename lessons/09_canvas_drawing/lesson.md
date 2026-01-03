# Lesson 9: Canvas and Drawing

## What is Canvas?

**Canvas** is a powerful widget for drawing graphics, creating games, visualizations, and custom UI elements.

Think of it as a blank drawing surface where you can create and manipulate shapes, images, and text.

## Creating a Canvas

```python
import tkinter as tk

root = tk.Tk()
canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack()
```

## Drawing Basic Shapes

### Line
```python
canvas.create_line(x1, y1, x2, y2, fill="color", width=2)
canvas.create_line(50, 50, 200, 100, fill="blue", width=3)
```

### Rectangle
```python
canvas.create_rectangle(x1, y1, x2, y2, fill="color", outline="color")
canvas.create_rectangle(50, 50, 200, 150, fill="lightblue", outline="blue", width=2)
```

### Oval/Circle
```python
canvas.create_oval(x1, y1, x2, y2, fill="color", outline="color")
# Circle: make width and height equal
canvas.create_oval(100, 100, 200, 200, fill="red")
```

### Polygon
```python
points = [x1, y1, x2, y2, x3, y3, ...]  # List of coordinates
canvas.create_polygon(points, fill="color", outline="color")
# Triangle
canvas.create_polygon(150, 50, 100, 150, 200, 150, fill="green")
```

### Arc
```python
canvas.create_arc(x1, y1, x2, y2, start=angle, extent=angle, fill="color")
# Half circle (180 degrees)
canvas.create_arc(50, 50, 150, 150, start=0, extent=180, fill="yellow")
```

### Text
```python
canvas.create_text(x, y, text="Hello", font=("Arial", 14), fill="color")
canvas.create_text(100, 100, text="Canvas Text", font=("Arial", 16, "bold"))
```

### Image
```python
from PIL import Image, ImageTk
img = Image.open("image.png")
photo = ImageTk.PhotoImage(img)
canvas.create_image(x, y, image=photo, anchor=tk.NW)
# Keep reference!
canvas.image = photo
```

## Common Options

```python
item = canvas.create_rectangle(
    x1, y1, x2, y2,
    fill="lightblue",      # Fill color
    outline="blue",        # Border color
    width=2,               # Border width
    dash=(5, 2),          # Dashed line (5px dash, 2px gap)
    stipple="gray50",     # Pattern fill
    tags="shape"          # Tag for grouping
)
```

## Manipulating Canvas Items

### Get Item ID
Drawing methods return an item ID:
```python
rect = canvas.create_rectangle(50, 50, 150, 150, fill="blue")
print(f"Item ID: {rect}")
```

### Move Items
```python
canvas.move(item_id, dx, dy)  # Move by offset
canvas.coords(item_id, x1, y1, x2, y2)  # Set new coordinates
```

### Delete Items
```python
canvas.delete(item_id)        # Delete specific item
canvas.delete("tag")          # Delete by tag
canvas.delete(tk.ALL)         # Delete everything
```

### Change Item Properties
```python
canvas.itemconfig(item_id, fill="red", width=5)
```

### Get Item Properties
```python
coords = canvas.coords(item_id)
color = canvas.itemcget(item_id, "fill")
```

## Tags

Tags group items for easier manipulation:

```python
# Create with tag
canvas.create_rectangle(50, 50, 100, 100, tags="player")
canvas.create_oval(60, 60, 90, 90, tags="player")

# Manipulate all items with tag
canvas.move("player", 10, 0)  # Move all
canvas.itemconfig("player", fill="red")  # Change all
canvas.delete("player")  # Delete all
```

## Canvas Events

Bind events to canvas or items:

```python
# Bind to entire canvas
canvas.bind("<Button-1>", on_click)

# Bind to specific item
canvas.tag_bind(item_id, "<Button-1>", on_item_click)

# Useful events
"<Button-1>"      # Left click
"<B1-Motion>"     # Drag with left button
"<Motion>"        # Mouse movement
"<Enter>"         # Mouse enters item
"<Leave>"         # Mouse leaves item
```

## Finding Items

```python
# Items at coordinates
items = canvas.find_overlapping(x1, y1, x2, y2)

# Items closest to point
item = canvas.find_closest(x, y)

# All items with tag
items = canvas.find_withtag("player")

# All items
items = canvas.find_all()
```

## Canvas Layers

Items are drawn in order (later = on top):

```python
# Raise/lower items
canvas.tag_raise(item_id)    # Bring to front
canvas.tag_lower(item_id)    # Send to back
canvas.tag_raise(item_id, above_item)  # Raise above specific item
```

## Scrollable Canvas

For large drawing areas:

```python
canvas = tk.Canvas(root, scrollregion=(0, 0, 2000, 2000))
h_scroll = tk.Scrollbar(root, orient=tk.HORIZONTAL, command=canvas.xview)
v_scroll = tk.Scrollbar(root, orient=tk.VERTICAL, command=canvas.yview)
canvas.config(xscrollcommand=h_scroll.set, yscrollcommand=v_scroll.set)

h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
canvas.pack(fill=tk.BOTH, expand=True)
```

## Animation Example

```python
def animate():
    canvas.move("ball", 5, 0)  # Move right
    coords = canvas.coords("ball")
    if coords[2] > 600:  # If past right edge
        canvas.coords("ball", 0, coords[1], 50, coords[3])  # Reset
    root.after(50, animate)  # Call again after 50ms

# Create ball
canvas.create_oval(0, 175, 50, 225, fill="red", tags="ball")
animate()
```

## Practical Applications

- **Drawing apps** - Paint, sketching
- **Games** - 2D games, platformers
- **Graphs/Charts** - Custom visualizations
- **Diagrams** - Flowcharts, mind maps
- **Image editing** - Basic image manipulation
- **Animations** - Moving graphics

## Best Practices

✅ **Store item IDs** - Save IDs for later manipulation  
✅ **Use tags** - Group related items  
✅ **Keep references** - Store PhotoImage references  
✅ **Batch operations** - Use `update_idletasks()` for smooth animation  
✅ **Clear unused items** - Delete items you don't need  

## Exercise

Create a simple drawing application with:
1. Canvas for drawing
2. Buttons to select shape (line, rectangle, circle)
3. Color picker
4. Click and drag to draw shapes
5. Clear button
6. Ability to move shapes after drawing

Check `09_exercise.py`!

## Key Takeaways

✅ Canvas is for graphics and custom drawing  
✅ Items have IDs for manipulation  
✅ Tags group multiple items  
✅ Use `move()` and `coords()` for animation  
✅ Bind events for interactivity  

---

**Next Lesson**: Images & Icons →
