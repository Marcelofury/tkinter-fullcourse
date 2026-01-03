# Lesson 4: Events and Bindings

## What are Events?

**Events** are actions that happen in your application:
- Mouse clicks
- Key presses
- Window resizing
- Mouse movement
- Widget focus changes

**Event binding** connects events to functions (event handlers).

## Two Ways to Handle Events

### 1. Command Parameter (Simple)
Built into certain widgets like Button:
```python
def on_click():
    print("Clicked!")

button = tk.Button(root, text="Click", command=on_click)
```

### 2. Bind Method (Flexible)
Works with any widget and any event:
```python
def on_click(event):
    print(f"Clicked at {event.x}, {event.y}")

widget.bind("<Button-1>", on_click)
```

## Common Event Patterns

### Mouse Events
```python
"<Button-1>"        # Left mouse button click
"<Button-2>"        # Middle mouse button click
"<Button-3>"        # Right mouse button click
"<Double-Button-1>" # Left double-click
"<Triple-Button-1>" # Left triple-click
"<ButtonRelease-1>" # Left button release
"<B1-Motion>"       # Drag with left button held
"<Motion>"          # Mouse movement (any button)
"<Enter>"           # Mouse enters widget
"<Leave>"           # Mouse leaves widget
```

### Keyboard Events
```python
"<Key>"             # Any key press
"<KeyPress-a>"      # Specific key ('a')
"<Return>"          # Enter key
"<Escape>"          # Escape key
"<space>"           # Spacebar
"<BackSpace>"       # Backspace
"<Delete>"          # Delete
"<Tab>"             # Tab
"<Up>", "<Down>"    # Arrow keys
"<Left>", "<Right>" # Arrow keys
"<F1>", "<F2>"      # Function keys
"<Control-c>"       # Ctrl+C
"<Alt-F4>"          # Alt+F4
"<Shift-A>"         # Shift+A
```

### Window Events
```python
"<Configure>"       # Window size/position changed
"<FocusIn>"         # Widget gets focus
"<FocusOut>"        # Widget loses focus
"<Destroy>"         # Widget is destroyed
```

## The Event Object

Event handlers receive an event object with useful info:

```python
def handler(event):
    print(f"Widget: {event.widget}")      # Which widget
    print(f"Position: ({event.x}, {event.y})")  # Mouse position
    print(f"Key: {event.char}")           # Character typed
    print(f"Key code: {event.keycode}")   # Key code
    print(f"Type: {event.type}")          # Event type
```

### Event Object Attributes
- `event.widget` - Widget that triggered event
- `event.x`, `event.y` - Mouse coordinates (relative to widget)
- `event.x_root`, `event.y_root` - Screen coordinates
- `event.char` - Character pressed (keyboard events)
- `event.keysym` - Key symbol (e.g., "Return", "Escape")
- `event.keycode` - Numeric key code
- `event.num` - Mouse button number
- `event.width`, `event.height` - New size (configure events)
- `event.type` - Event type

## Binding Levels

### Widget-specific
```python
widget.bind("<Button-1>", handler)  # Only this widget
```

### Class-wide
```python
root.bind_class("Entry", "<Control-a>", select_all)  # All Entry widgets
```

### Application-wide
```python
root.bind_all("<Escape>", quit_app)  # Any widget in app
```

## Unbinding Events

```python
widget.unbind("<Button-1>")  # Remove binding
```

## Lambda Functions with Events

Pass extra arguments to event handlers:

```python
for i in range(5):
    btn = tk.Button(root, text=f"Button {i}")
    btn.bind("<Button-1>", lambda e, num=i: print(f"Button {num} clicked"))
    btn.pack()
```

## Event Sequences

Multiple events in order:
```python
"<Control-Shift-Key-A>"  # Ctrl+Shift+A
"<Alt-Button-1>"         # Alt + left click
```

## Practical Examples

### Hover Effect
```python
def on_enter(e):
    button.config(bg="lightblue")

def on_leave(e):
    button.config(bg="SystemButtonFace")

button.bind("<Enter>", on_enter)
button.bind("<Leave>", on_leave)
```

### Live Character Counter
```python
def count_chars(event):
    count = len(entry.get())
    label.config(text=f"{count} characters")

entry.bind("<KeyRelease>", count_chars)
```

### Draggable Widget
```python
def start_drag(event):
    widget.startX = event.x
    widget.startY = event.y

def on_drag(event):
    x = widget.winfo_x() - widget.startX + event.x
    y = widget.winfo_y() - widget.startY + event.y
    widget.place(x=x, y=y)

widget.bind("<Button-1>", start_drag)
widget.bind("<B1-Motion>", on_drag)
```

## Exercise

Create an interactive drawing app:
- Click and drag to draw on a canvas
- Right-click to clear
- Show mouse coordinates in real-time

Check `04_exercise.py`!

## Key Takeaways

✅ Events are user actions (clicks, keys, etc.)  
✅ Use `bind()` to connect events to functions  
✅ Event handlers receive an event object  
✅ `<Button-1>` for left click, `<Key>` for keyboard  
✅ Lambda functions pass extra arguments  

---

**Next Lesson**: Styling & Themes →
