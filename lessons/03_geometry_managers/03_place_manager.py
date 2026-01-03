"""
Lesson 3: Place Geometry Manager
=================================
Absolute and relative positioning
"""

import tkinter as tk

root = tk.Tk()
root.title("Place Geometry Manager")
root.geometry("600x500")

# ===== EXAMPLE 1: Absolute Positioning =====
frame1 = tk.Frame(root, bg="lightgray", width=600, height=150)
frame1.pack(fill=tk.X)
frame1.pack_propagate(False)  # Maintain frame size

tk.Label(frame1, text="Example 1: Absolute Positioning (x, y in pixels)", 
         bg="lightgray", font=("Arial", 10, "bold")).place(x=10, y=10)

tk.Button(frame1, text="At (50, 50)", bg="lightblue").place(x=50, y=50)
tk.Button(frame1, text="At (200, 50)", bg="lightgreen").place(x=200, y=50)
tk.Button(frame1, text="At (350, 50)", bg="lightyellow").place(x=350, y=50)
tk.Button(frame1, text="At (125, 100)", bg="lightcoral").place(x=125, y=100)

# ===== EXAMPLE 2: Relative Positioning =====
frame2 = tk.Frame(root, bg="lightblue", width=600, height=150)
frame2.pack(fill=tk.X, pady=5)
frame2.pack_propagate(False)

tk.Label(frame2, text="Example 2: Relative Positioning (relx, rely: 0.0 to 1.0)", 
         bg="lightblue", font=("Arial", 10, "bold")).place(x=10, y=10)

# relx=0.5, rely=0.5 means 50% from left and 50% from top
tk.Button(frame2, text="Center", bg="yellow").place(relx=0.5, rely=0.5, anchor=tk.CENTER)

# Corners using relative positioning
tk.Button(frame2, text="Top-Left", bg="lightgreen").place(relx=0, rely=0, anchor=tk.NW)
tk.Button(frame2, text="Top-Right", bg="lightcoral").place(relx=1, rely=0, anchor=tk.NE)
tk.Button(frame2, text="Bottom-Left", bg="lightpink").place(relx=0, rely=1, anchor=tk.SW)
tk.Button(frame2, text="Bottom-Right", bg="lavender").place(relx=1, rely=1, anchor=tk.SE)

# ===== EXAMPLE 3: Relative Size =====
frame3 = tk.Frame(root, bg="lightgreen", width=600, height=150)
frame3.pack(fill=tk.X, pady=5)
frame3.pack_propagate(False)

tk.Label(frame3, text="Example 3: Relative Width and Height", 
         bg="lightgreen", font=("Arial", 10, "bold")).place(x=10, y=10)

# Button taking 80% width and 30% height, centered
tk.Button(
    frame3,
    text="80% Width, 30% Height",
    bg="orange"
).place(relx=0.5, rely=0.5, relwidth=0.8, relheight=0.3, anchor=tk.CENTER)

# ===== EXAMPLE 4: Overlapping Widgets =====
frame4 = tk.Frame(root, bg="white", width=600, height=150)
frame4.pack(fill=tk.BOTH, expand=True, pady=5)

tk.Label(frame4, text="Example 4: Overlapping Widgets", 
         bg="white", font=("Arial", 10, "bold")).place(x=10, y=10)

# Create overlapping buttons
tk.Button(frame4, text="Layer 1", bg="red", fg="white", width=15, height=3).place(x=100, y=50)
tk.Button(frame4, text="Layer 2", bg="green", fg="white", width=15, height=3).place(x=150, y=70)
tk.Button(frame4, text="Layer 3", bg="blue", fg="white", width=15, height=3).place(x=200, y=90)

# Note explaining place usage
note = tk.Label(
    frame4,
    text="⚠️ Place is powerful but makes responsive layouts harder.\nUse Grid for most applications!",
    bg="lightyellow",
    fg="red",
    justify=tk.LEFT,
    padx=10,
    pady=5
)
note.place(relx=0.98, rely=0.95, anchor=tk.SE)

root.mainloop()
