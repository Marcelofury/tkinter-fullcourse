# Lesson 2: Widgets Basics

## What are Widgets?

**Widgets** are the building blocks of GUI applications - buttons, labels, text boxes, etc. They're the visual elements users interact with.

## Common Tkinter Widgets

### 1. Label
Displays text or images
```python
label = tk.Label(root, text="Hello World")
```

### 2. Button
Clickable button that triggers actions
```python
button = tk.Button(root, text="Click Me", command=function_name)
```

### 3. Entry
Single-line text input
```python
entry = tk.Entry(root)
```

### 4. Text
Multi-line text input
```python
text = tk.Text(root, height=10, width=30)
```

### 5. Checkbutton
Checkbox for yes/no options
```python
checkbox = tk.Checkbutton(root, text="I agree")
```

### 6. Radiobutton
Select one option from multiple choices
```python
radio = tk.Radiobutton(root, text="Option 1", value=1)
```

### 7. Listbox
List of selectable items
```python
listbox = tk.Listbox(root)
```

### 8. Scale (Slider)
Select a value by sliding
```python
scale = tk.Scale(root, from_=0, to=100)
```

## Widget Creation Pattern

All widgets follow the same pattern:

```python
widget = WidgetType(parent, options...)
widget.pack()  # or .grid() or .place() to display
```

## Common Widget Options

```python
widget = tk.Label(
    root,                    # parent widget
    text="Hello",           # text content
    font=("Arial", 14),     # font family and size
    fg="blue",              # foreground (text) color
    bg="white",             # background color
    width=20,               # width in characters
    height=2,               # height in lines
    padx=10,                # internal padding x
    pady=5,                 # internal padding y
    relief=tk.RAISED,       # border style
    borderwidth=2           # border width
)
```

## Getting and Setting Widget Values

### Label
```python
label.config(text="New Text")
current_text = label.cget("text")
```

### Entry
```python
entry.insert(0, "Default text")
value = entry.get()
entry.delete(0, tk.END)
```

### Text
```python
text.insert("1.0", "Hello\nWorld")
content = text.get("1.0", tk.END)
text.delete("1.0", tk.END)
```

### Checkbutton
```python
var = tk.BooleanVar()
check = tk.Checkbutton(root, variable=var)
is_checked = var.get()
```

## Exercise

Create an application with:
1. A label saying "Enter your name:"
2. An entry box for input
3. A button that shows the entered name in another label

Check `02_exercise.py` for the template!

## Key Takeaways

✅ Widgets are UI elements (buttons, labels, etc.)  
✅ All widgets need a parent (usually root)  
✅ Use `.get()` to retrieve values  
✅ Use `.config()` or `.insert()` to set values  
✅ Must call `.pack()`, `.grid()`, or `.place()` to display  

---

**Next Lesson**: Geometry Managers →
