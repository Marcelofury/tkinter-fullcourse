"""
Lesson 6: Basic Frames
=======================
Using frames to organize widgets
"""

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Basic Frames")
root.geometry("700x600")
root.configure(bg="#ecf0f1")

# ===== EXAMPLE 1: Basic Frame =====
example1 = tk.LabelFrame(root, text="Example 1: Basic Frame", padx=10, pady=10, bg="#ecf0f1")
example1.pack(padx=10, pady=10, fill=tk.X)

# Create a simple frame
basic_frame = tk.Frame(example1, bg="lightblue", relief=tk.RAISED, borderwidth=3)
basic_frame.pack(padx=5, pady=5)

tk.Label(basic_frame, text="This is inside a frame", bg="lightblue", 
         font=("Arial", 11)).pack(padx=20, pady=10)
tk.Button(basic_frame, text="Frame Button").pack(pady=5)

# ===== EXAMPLE 2: LabelFrame =====
example2 = tk.LabelFrame(root, text="Example 2: LabelFrame (Frame with Title)", 
                         padx=10, pady=10, bg="#ecf0f1")
example2.pack(padx=10, pady=10, fill=tk.X)

# LabelFrame with title
settings_frame = tk.LabelFrame(example2, text="User Settings", font=("Arial", 10, "bold"),
                              padx=15, pady=15, bg="white")
settings_frame.pack(fill=tk.X, pady=5)

tk.Checkbutton(settings_frame, text="Enable notifications", bg="white").pack(anchor=tk.W)
tk.Checkbutton(settings_frame, text="Dark mode", bg="white").pack(anchor=tk.W)
tk.Checkbutton(settings_frame, text="Auto-save", bg="white").pack(anchor=tk.W)

# ===== EXAMPLE 3: Multiple Frames Side by Side =====
example3 = tk.LabelFrame(root, text="Example 3: Multiple Frames", 
                         padx=10, pady=10, bg="#ecf0f1")
example3.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Container for side-by-side frames
container = tk.Frame(example3, bg="#ecf0f1")
container.pack(fill=tk.BOTH, expand=True)

# Left frame
left_frame = tk.LabelFrame(container, text="Left Panel", bg="lightblue", 
                          padx=10, pady=10)
left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

for i in range(3):
    tk.Button(left_frame, text=f"Left Button {i+1}").pack(pady=2, fill=tk.X)

# Center frame
center_frame = tk.LabelFrame(container, text="Center Panel", bg="lightgreen", 
                            padx=10, pady=10)
center_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

tk.Label(center_frame, text="Main Content Area", bg="lightgreen", 
         font=("Arial", 12)).pack(pady=20)

# Right frame
right_frame = tk.LabelFrame(container, text="Right Panel", bg="lightyellow", 
                           padx=10, pady=10)
right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

for i in range(3):
    tk.Label(right_frame, text=f"Info {i+1}", bg="lightyellow").pack(pady=2)

# ===== EXAMPLE 4: Frame with Grid Inside =====
example4 = tk.LabelFrame(root, text="Example 4: Grid Layout Inside Frame", 
                         padx=10, pady=10, bg="#ecf0f1")
example4.pack(padx=10, pady=10, fill=tk.X)

grid_frame = tk.Frame(example4, bg="white", relief=tk.SUNKEN, borderwidth=2)
grid_frame.pack(pady=5)

# Create a grid of buttons inside the frame
colors = ["red", "green", "blue", "yellow", "orange", "purple"]
for i, color in enumerate(colors):
    row = i // 3
    col = i % 3
    tk.Button(grid_frame, text=color.title(), bg=color, 
             fg="white" if color != "yellow" else "black", 
             width=10, height=2).grid(row=row, column=col, padx=5, pady=5)

# Info label
tk.Label(example4, text="Notice: Grid geometry manager used inside the frame", 
         fg="gray", bg="#ecf0f1", font=("Arial", 9, "italic")).pack()

root.mainloop()
