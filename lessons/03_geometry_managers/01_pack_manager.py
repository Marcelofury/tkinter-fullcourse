"""
Lesson 3: Pack Geometry Manager
================================
Stacking widgets vertically and horizontally
"""

import tkinter as tk

root = tk.Tk()
root.title("Pack Geometry Manager")
root.geometry("500x400")

# ===== BASIC PACK (Top to Bottom) =====
frame1 = tk.Frame(root, bg="lightgray", height=100)
frame1.pack(fill=tk.X, pady=5)

tk.Label(frame1, text="Example 1: Basic Pack (Top to Bottom)", bg="lightgray").pack()

tk.Button(frame1, text="Button 1").pack()
tk.Button(frame1, text="Button 2").pack()
tk.Button(frame1, text="Button 3").pack()

# ===== PACK WITH SIDE =====
frame2 = tk.Frame(root, bg="lightblue", height=100)
frame2.pack(fill=tk.X, pady=5)

tk.Label(frame2, text="Example 2: Pack with Side (Left to Right)", bg="lightblue").pack()

container = tk.Frame(frame2, bg="lightblue")
container.pack()

tk.Button(container, text="Left 1").pack(side=tk.LEFT, padx=5)
tk.Button(container, text="Left 2").pack(side=tk.LEFT, padx=5)
tk.Button(container, text="Left 3").pack(side=tk.LEFT, padx=5)

# ===== PACK WITH FILL AND EXPAND =====
frame3 = tk.Frame(root, bg="lightgreen")
frame3.pack(fill=tk.BOTH, expand=True, pady=5)

tk.Label(frame3, text="Example 3: Fill and Expand", bg="lightgreen").pack()

tk.Button(frame3, text="No Fill/Expand").pack(pady=5)
tk.Button(frame3, text="Fill X", bg="yellow").pack(fill=tk.X, pady=5)
tk.Button(frame3, text="Fill Both + Expand", bg="orange").pack(fill=tk.BOTH, expand=True, pady=5)

# ===== PACK WITH PADDING =====
frame4 = tk.Frame(root, bg="lightcoral", height=80)
frame4.pack(fill=tk.X, pady=5)

tk.Label(frame4, text="Example 4: Padding", bg="lightcoral").pack()

tk.Button(
    frame4,
    text="Padded Button",
    padx=20,      # Internal padding
    pady=10
).pack(pady=5)   # External padding

root.mainloop()
