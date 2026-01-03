# Lesson 5: Styling and Themes

## Making Your GUI Look Professional

Tkinter apps can look modern and professional with proper styling!

## Basic Styling Options

### Colors
```python
widget.config(
    fg="color",      # Foreground (text) color
    bg="color"       # Background color
)
```

**Color formats:**
- Named: `"red"`, `"blue"`, `"lightgray"`
- Hex: `"#FF0000"`, `"#3498db"`, `"#2ecc71"`
- RGB: Use hex format

### Fonts
```python
widget.config(font=("Family", size, "style"))
```

**Examples:**
```python
font=("Arial", 12)
font=("Helvetica", 14, "bold")
font=("Courier", 10, "italic")
font=("Times", 16, "bold italic")
```

**Common font families:**
- Arial, Helvetica (sans-serif)
- Times, Times New Roman (serif)
- Courier, Courier New (monospace)
- Comic Sans MS (informal)
- Verdana, Tahoma (modern)

### Border and Relief
```python
widget.config(
    relief=tk.FLAT,    # Border style
    borderwidth=2      # Border width
)
```

**Relief styles:**
- `tk.FLAT` - No border
- `tk.RAISED` - Raised 3D
- `tk.SUNKEN` - Sunken 3D
- `tk.GROOVE` - Grooved border
- `tk.RIDGE` - Ridge border
- `tk.SOLID` - Solid border

### Cursor
```python
widget.config(cursor="hand2")  # Change mouse cursor
```

**Common cursors:**
- `"arrow"` - Default
- `"hand2"` - Pointing hand
- `"ibeam"` - Text cursor
- `"watch"` - Waiting
- `"cross"` - Crosshair
- `"plus"` - Plus sign

## TTK - Themed Widgets

**ttk** (Themed Tkinter) provides modern, styled widgets:

```python
from tkinter import ttk

# Use ttk widgets instead of tk widgets
button = ttk.Button(root, text="Modern Button")
entry = ttk.Entry(root)
label = ttk.Label(root, text="Styled Label")
```

### TTK vs TK Widgets

| Feature | TK | TTK |
|---------|-----|-----|
| Appearance | Basic | Modern, themed |
| Platform | Universal | Native look |
| Styling | Manual | Theme-based |
| Widgets | More | Essential ones |

### Common TTK Widgets
- `ttk.Button`
- `ttk.Label`
- `ttk.Entry`
- `ttk.Combobox` (dropdown)
- `ttk.Checkbutton`
- `ttk.Radiobutton`
- `ttk.Frame`
- `ttk.Notebook` (tabs)
- `ttk.Progressbar`
- `ttk.Treeview` (table)
- `ttk.Separator`
- `ttk.Scale`

### TTK Themes

Built-in themes:
```python
style = ttk.Style()
print(style.theme_names())  # List available themes

# Apply a theme
style.theme_use("clam")     # Modern
style.theme_use("alt")      # Alternative
style.theme_use("default")  # Default
style.theme_use("classic")  # Classic
```

### Custom TTK Styling

```python
style = ttk.Style()

# Configure a widget style
style.configure(
    "Custom.TButton",
    font=("Arial", 12),
    foreground="white",
    background="#3498db"
)

# Use custom style
button = ttk.Button(root, text="Styled", style="Custom.TButton")
```

### TTK State-based Styling

```python
# Configure appearance for different states
style.map(
    "Custom.TButton",
    background=[("active", "#2980b9"), ("disabled", "#bdc3c7")],
    foreground=[("disabled", "#7f8c8d")]
)
```

## Color Schemes

### Professional Color Palettes

**Modern Blue:**
```python
PRIMARY = "#3498db"
SECONDARY = "#2ecc71"
BACKGROUND = "#ecf0f1"
TEXT = "#2c3e50"
```

**Dark Theme:**
```python
PRIMARY = "#1e1e1e"
SECONDARY = "#007acc"
BACKGROUND = "#252526"
TEXT = "#cccccc"
```

**Material Design:**
```python
PRIMARY = "#2196F3"
SECONDARY = "#FFC107"
BACKGROUND = "#FFFFFF"
TEXT = "#212121"
```

## Layout and Spacing

Good spacing makes GUIs look professional:

```python
# Padding (space around widget)
widget.pack(padx=10, pady=5)
widget.grid(padx=10, pady=5)

# Internal padding
widget.config(padx=10, pady=5)
```

## Complete Styling Example

```python
import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.configure(bg="#ecf0f1")

# Color scheme
PRIMARY = "#3498db"
SECONDARY = "#2ecc71"
BG = "#ecf0f1"
TEXT = "#2c3e50"

# Modern button
button = tk.Button(
    root,
    text="Click Me",
    font=("Arial", 12, "bold"),
    fg="white",
    bg=PRIMARY,
    relief=tk.FLAT,
    padx=20,
    pady=10,
    cursor="hand2"
)
button.pack(pady=20)
```

## Best Practices

✅ **Consistency** - Use same colors/fonts throughout  
✅ **Contrast** - Ensure text is readable  
✅ **Spacing** - Don't cram widgets together  
✅ **Simplicity** - Less is more  
✅ **TTK** - Use ttk for modern look  
✅ **Color palette** - Stick to 2-3 main colors  

## Exercise

Create a modern login form with:
- Styled labels and entries
- Professional color scheme
- Consistent spacing
- Modern buttons
- Use both tk and ttk widgets

Check `05_exercise.py`!

## Key Takeaways

✅ Use colors, fonts, and relief for styling  
✅ ttk widgets provide modern appearance  
✅ Themes give consistent look  
✅ Good spacing improves UX  
✅ Color schemes make apps professional  

---

**Next Lesson**: Frames & Organization →
