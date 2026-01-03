"""
Lesson 5: Basic Styling - Colors, Fonts, and Relief
====================================================
Making widgets look professional with basic styling
"""

import tkinter as tk

root = tk.Tk()
root.title("Basic Styling")
root.geometry("700x600")
root.configure(bg="#ecf0f1")

# Color scheme
PRIMARY = "#3498db"
SECONDARY = "#2ecc71"
ACCENT = "#e74c3c"
BG = "#ecf0f1"
TEXT = "#2c3e50"

# ===== EXAMPLE 1: Colors =====
frame1 = tk.LabelFrame(root, text="Colors", padx=10, pady=10, bg=BG, font=("Arial", 10, "bold"))
frame1.pack(padx=10, pady=10, fill=tk.X)

# Different color specifications
tk.Button(frame1, text="Named Color", bg="lightblue", fg="darkblue", width=15).pack(side=tk.LEFT, padx=5)
tk.Button(frame1, text="Hex Color", bg="#3498db", fg="white", width=15).pack(side=tk.LEFT, padx=5)
tk.Button(frame1, text="System Color", bg="SystemButtonFace", width=15).pack(side=tk.LEFT, padx=5)

# ===== EXAMPLE 2: Fonts =====
frame2 = tk.LabelFrame(root, text="Fonts", padx=10, pady=10, bg=BG, font=("Arial", 10, "bold"))
frame2.pack(padx=10, pady=10, fill=tk.X)

fonts = [
    ("Arial", 12),
    ("Helvetica", 12, "bold"),
    ("Courier", 12, "italic"),
    ("Times", 12, "bold italic"),
]

for font in fonts:
    tk.Label(frame2, text=f"Font: {font}", font=font, bg=BG).pack(anchor=tk.W, pady=2)

# ===== EXAMPLE 3: Relief Styles =====
frame3 = tk.LabelFrame(root, text="Relief Styles", padx=10, pady=10, bg=BG, 
                      font=("Arial", 10, "bold"))
frame3.pack(padx=10, pady=10, fill=tk.X)

reliefs = [tk.FLAT, tk.RAISED, tk.SUNKEN, tk.GROOVE, tk.RIDGE, tk.SOLID]
relief_names = ["FLAT", "RAISED", "SUNKEN", "GROOVE", "RIDGE", "SOLID"]

for relief, name in zip(reliefs, relief_names):
    tk.Label(
        frame3,
        text=name,
        relief=relief,
        borderwidth=3,
        width=12,
        height=2,
        bg="white"
    ).pack(side=tk.LEFT, padx=5)

# ===== EXAMPLE 4: Cursor Styles =====
frame4 = tk.LabelFrame(root, text="Cursor Styles (Hover over buttons)", 
                      padx=10, pady=10, bg=BG, font=("Arial", 10, "bold"))
frame4.pack(padx=10, pady=10, fill=tk.X)

cursors = ["arrow", "hand2", "ibeam", "watch", "cross", "plus"]

for cursor in cursors:
    tk.Button(frame4, text=cursor, cursor=cursor, width=10).pack(side=tk.LEFT, padx=5)

# ===== EXAMPLE 5: Professional Button Styles =====
frame5 = tk.LabelFrame(root, text="Professional Button Styles", 
                      padx=10, pady=10, bg=BG, font=("Arial", 10, "bold"))
frame5.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Primary button
primary_btn = tk.Button(
    frame5,
    text="Primary Action",
    font=("Arial", 11, "bold"),
    fg="white",
    bg=PRIMARY,
    relief=tk.FLAT,
    padx=20,
    pady=10,
    cursor="hand2",
    activebackground="#2980b9",
    activeforeground="white"
)
primary_btn.pack(pady=5)

# Success button
success_btn = tk.Button(
    frame5,
    text="Success Action",
    font=("Arial", 11, "bold"),
    fg="white",
    bg=SECONDARY,
    relief=tk.FLAT,
    padx=20,
    pady=10,
    cursor="hand2",
    activebackground="#27ae60",
    activeforeground="white"
)
success_btn.pack(pady=5)

# Danger button
danger_btn = tk.Button(
    frame5,
    text="Danger Action",
    font=("Arial", 11, "bold"),
    fg="white",
    bg=ACCENT,
    relief=tk.FLAT,
    padx=20,
    pady=10,
    cursor="hand2",
    activebackground="#c0392b",
    activeforeground="white"
)
danger_btn.pack(pady=5)

# Outline button
outline_btn = tk.Button(
    frame5,
    text="Outline Button",
    font=("Arial", 11),
    fg=PRIMARY,
    bg=BG,
    relief=tk.SOLID,
    borderwidth=2,
    padx=20,
    pady=8,
    cursor="hand2"
)
outline_btn.pack(pady=5)

# Hover effects
def on_enter(e):
    e.widget.config(relief=tk.RAISED)

def on_leave(e):
    e.widget.config(relief=tk.FLAT)

for btn in [primary_btn, success_btn, danger_btn]:
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

root.mainloop()
