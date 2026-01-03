"""
Lesson 4: Advanced Event Handling
==================================
Window events, focus, and event propagation
"""

import tkinter as tk

root = tk.Tk()
root.title("Advanced Event Handling")
root.geometry("600x500")

# ===== EXAMPLE 1: Window Events =====
frame1 = tk.LabelFrame(root, text="Example 1: Window Events", padx=10, pady=10)
frame1.pack(padx=10, pady=10, fill=tk.X)

window_label = tk.Label(frame1, text="Resize the window...", font=("Arial", 11))
window_label.pack()

def on_configure(event):
    window_label.config(
        text=f"Window size: {root.winfo_width()}x{root.winfo_height()}"
    )

root.bind("<Configure>", on_configure)

# ===== EXAMPLE 2: Focus Events =====
frame2 = tk.LabelFrame(root, text="Example 2: Focus Events", padx=10, pady=10)
frame2.pack(padx=10, pady=10, fill=tk.X)

focus_label = tk.Label(frame2, text="Click on the entries to see focus events", 
                      font=("Arial", 11))
focus_label.pack()

def on_focus_in(event):
    event.widget.config(bg="lightyellow")
    focus_label.config(text=f"Focus gained by {event.widget._name}")

def on_focus_out(event):
    event.widget.config(bg="white")
    focus_label.config(text=f"Focus lost by {event.widget._name}")

entry_frame = tk.Frame(frame2)
entry_frame.pack(pady=5)

for i in range(3):
    entry = tk.Entry(entry_frame, width=15, name=f"entry{i+1}")
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)
    entry.pack(side=tk.LEFT, padx=5)

# ===== EXAMPLE 3: Event with Lambda and Extra Args =====
frame3 = tk.LabelFrame(root, text="Example 3: Lambda with Extra Arguments", 
                      padx=10, pady=10)
frame3.pack(padx=10, pady=10, fill=tk.X)

lambda_label = tk.Label(frame3, text="Click any button", font=("Arial", 11))
lambda_label.pack()

button_frame = tk.Frame(frame3)
button_frame.pack(pady=5)

colors = ["Red", "Green", "Blue", "Yellow", "Purple"]

def button_clicked(color, event):
    lambda_label.config(text=f"You clicked: {color}", fg=color.lower())

for color in colors:
    btn = tk.Button(button_frame, text=color, width=10, bg=color.lower(), 
                   fg="white" if color != "Yellow" else "black")
    # Using lambda to pass extra argument
    btn.bind("<Button-1>", lambda e, c=color: button_clicked(c, e))
    btn.pack(side=tk.LEFT, padx=2)

# ===== EXAMPLE 4: Binding Levels =====
frame4 = tk.LabelFrame(root, text="Example 4: Binding Levels", padx=10, pady=10)
frame4.pack(padx=10, pady=10, fill=tk.X)

levels_label = tk.Label(frame4, text="Different binding levels demonstrated", 
                       font=("Arial", 11))
levels_label.pack()

# Widget-specific binding
widget_btn = tk.Button(frame4, text="Widget-specific")
widget_btn.pack(pady=2)
widget_btn.bind("<Button-1>", lambda e: levels_label.config(
    text="Widget-specific binding triggered"
))

# Application-wide binding (works anywhere)
root.bind_all("<Control-q>", lambda e: levels_label.config(
    text="App-wide binding: Ctrl+Q (works everywhere)"
))

tk.Label(frame4, text="Try: Click button, or press Ctrl+Q anywhere", 
         fg="gray").pack()

# ===== EXAMPLE 5: Unbinding Events =====
frame5 = tk.LabelFrame(root, text="Example 5: Unbinding Events", padx=10, pady=10)
frame5.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

unbind_label = tk.Label(frame5, text="Click count: 0", font=("Arial", 12, "bold"))
unbind_label.pack(pady=5)

click_count = [0]  # Using list to modify in nested function

def count_clicks(event):
    click_count[0] += 1
    unbind_label.config(text=f"Click count: {click_count[0]}")
    if click_count[0] >= 5:
        unbind_label.config(text="Button disabled after 5 clicks!", fg="red")
        click_btn.unbind("<Button-1>")
        click_btn.config(state=tk.DISABLED)

click_btn = tk.Button(frame5, text="Click Me (max 5 times)", width=20, height=2,
                     bg="#3498db", fg="white", font=("Arial", 11))
click_btn.bind("<Button-1>", count_clicks)
click_btn.pack(pady=5)

def reset():
    click_count[0] = 0
    unbind_label.config(text="Click count: 0", fg="black")
    click_btn.config(state=tk.NORMAL)
    click_btn.bind("<Button-1>", count_clicks)

tk.Button(frame5, text="Reset", command=reset, bg="#2ecc71", fg="white").pack()

root.mainloop()
