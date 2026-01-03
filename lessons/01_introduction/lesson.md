# Lesson 1: Introduction to Tkinter

## What is Tkinter?

**Tkinter** (Tk interface) is Python's standard GUI (Graphical User Interface) library. It's:
- **Built-in**: Comes with Python, no installation needed
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Lightweight**: Fast and efficient
- **Easy to learn**: Simple, intuitive API

## Why Learn Tkinter?

- Create desktop applications quickly
- Add visual interfaces to Python scripts
- Build tools for personal or professional use
- Foundation for understanding other GUI frameworks

## Basic Concepts

### The Main Window (Root)
Every Tkinter app starts with a main window called the "root"

### Widgets
UI elements like buttons, labels, text boxes, etc.

### Event Loop
Keeps the application running and responsive to user actions

## Your First Tkinter Program

Let's create a simple window!

Run `01_first_window.py` to see your first Tkinter application.

## Understanding the Code

```python
import tkinter as tk

# 1. Create the main window
root = tk.Tk()

# 2. Set window properties
root.title("My First App")
root.geometry("400x300")

# 3. Start the event loop
root.mainloop()
```

**Line by line:**
1. `import tkinter as tk` - Import the library
2. `root = tk.Tk()` - Create the main application window
3. `root.title()` - Set the window title
4. `root.geometry()` - Set window size (width x height)
5. `root.mainloop()` - Start the application (keeps window open)

## Common Window Methods

```python
root.title("Window Title")        # Set title
root.geometry("600x400")          # Set size (WxH)
root.geometry("600x400+100+50")   # Size + position (WxH+X+Y)
root.resizable(False, False)      # Disable resizing
root.minsize(300, 200)            # Minimum size
root.maxsize(800, 600)            # Maximum size
root.configure(bg="white")        # Background color
root.iconbitmap("icon.ico")       # Set window icon (Windows)
```

## Exercise

Create a window with:
- Title: "My Practice Window"
- Size: 500x400 pixels
- Background color: light blue
- Not resizable

Try it in `01_exercise.py`!

## Key Takeaways

✅ Tkinter is Python's built-in GUI library  
✅ Every app needs a root window and mainloop  
✅ `geometry()` controls window size and position  
✅ `mainloop()` must be called last to start the app  

---

**Next Lesson**: Widgets Basics →
