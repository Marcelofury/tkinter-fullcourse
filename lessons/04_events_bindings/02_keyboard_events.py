"""
Lesson 4: Keyboard Events
==========================
Handling key presses and keyboard input
"""

import tkinter as tk

root = tk.Tk()
root.title("Keyboard Events")
root.geometry("600x500")

# ===== EXAMPLE 1: Basic Key Presses =====
frame1 = tk.LabelFrame(root, text="Example 1: Key Press Detection", padx=10, pady=10)
frame1.pack(padx=10, pady=10, fill=tk.X)

key_label = tk.Label(frame1, text="Click here and press any key", bg="lightyellow", 
                     font=("Arial", 12), pady=10)
key_label.pack(fill=tk.X)

def on_key_press(event):
    key_label.config(
        text=f"Key: '{event.char}' | KeySym: {event.keysym} | KeyCode: {event.keycode}"
    )

key_label.bind("<Key>", on_key_press)
key_label.focus_set()  # Give focus to receive keyboard events

# ===== EXAMPLE 2: Specific Key Bindings =====
frame2 = tk.LabelFrame(root, text="Example 2: Specific Keys", padx=10, pady=10)
frame2.pack(padx=10, pady=10, fill=tk.X)

specific_label = tk.Label(frame2, text="Try: Enter, Escape, Space, Arrow keys", 
                         font=("Arial", 11))
specific_label.pack()

def on_enter(event):
    specific_label.config(text="✓ Enter key pressed!", fg="green")

def on_escape(event):
    specific_label.config(text="✗ Escape key pressed!", fg="red")

def on_space(event):
    specific_label.config(text="␣ Space bar pressed!", fg="blue")

def on_arrow(event):
    specific_label.config(text=f"→ Arrow key pressed: {event.keysym}", fg="purple")

root.bind("<Return>", on_enter)
root.bind("<Escape>", on_escape)
root.bind("<space>", on_space)
root.bind("<Up>", lambda e: on_arrow(e))
root.bind("<Down>", lambda e: on_arrow(e))
root.bind("<Left>", lambda e: on_arrow(e))
root.bind("<Right>", lambda e: on_arrow(e))

# ===== EXAMPLE 3: Keyboard Shortcuts =====
frame3 = tk.LabelFrame(root, text="Example 3: Keyboard Shortcuts", padx=10, pady=10)
frame3.pack(padx=10, pady=10, fill=tk.X)

shortcut_label = tk.Label(frame3, text="Try: Ctrl+N, Ctrl+O, Ctrl+S", 
                         font=("Arial", 11))
shortcut_label.pack()

def new_file(event):
    shortcut_label.config(text="📄 New File (Ctrl+N)", fg="green")

def open_file(event):
    shortcut_label.config(text="📂 Open File (Ctrl+O)", fg="blue")

def save_file(event):
    shortcut_label.config(text="💾 Save File (Ctrl+S)", fg="purple")

root.bind("<Control-n>", new_file)
root.bind("<Control-o>", open_file)
root.bind("<Control-s>", save_file)

# ===== EXAMPLE 4: Live Character Counter =====
frame4 = tk.LabelFrame(root, text="Example 4: Live Character Counter", padx=10, pady=10)
frame4.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

tk.Label(frame4, text="Type in the text box:", font=("Arial", 11)).pack(anchor=tk.W)

text_entry = tk.Text(frame4, height=5, font=("Arial", 10), wrap=tk.WORD)
text_entry.pack(fill=tk.BOTH, expand=True, pady=5)

counter_label = tk.Label(frame4, text="Characters: 0 | Words: 0 | Lines: 1", 
                        font=("Arial", 10), fg="blue")
counter_label.pack()

def update_counter(event):
    content = text_entry.get("1.0", tk.END)
    chars = len(content) - 1  # Subtract trailing newline
    words = len(content.split())
    lines = content.count('\n')
    counter_label.config(text=f"Characters: {chars} | Words: {words} | Lines: {lines}")

text_entry.bind("<KeyRelease>", update_counter)

# ===== EXAMPLE 5: Key Control =====
frame5 = tk.LabelFrame(root, text="Example 5: Move with Arrow Keys", padx=10, pady=10)
frame5.pack(padx=10, pady=10, fill=tk.X)

move_canvas = tk.Canvas(frame5, bg="lightgray", height=100)
move_canvas.pack(fill=tk.X)

# Create a movable square
square = move_canvas.create_rectangle(50, 40, 80, 70, fill="red")

def move_square(event):
    speed = 10
    if event.keysym == "Up":
        move_canvas.move(square, 0, -speed)
    elif event.keysym == "Down":
        move_canvas.move(square, 0, speed)
    elif event.keysym == "Left":
        move_canvas.move(square, -speed, 0)
    elif event.keysym == "Right":
        move_canvas.move(square, speed, 0)

root.bind("<Up>", move_square)
root.bind("<Down>", move_square)
root.bind("<Left>", move_square)
root.bind("<Right>", move_square)

tk.Label(frame5, text="Use arrow keys to move the red square", fg="gray").pack()

root.mainloop()
