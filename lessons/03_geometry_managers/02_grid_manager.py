"""
Lesson 3: Grid Geometry Manager
================================
Organizing widgets in rows and columns
"""

import tkinter as tk

root = tk.Tk()
root.title("Grid Geometry Manager")
root.geometry("600x500")

# ===== EXAMPLE 1: Basic Grid Layout =====
frame1 = tk.LabelFrame(root, text="Example 1: Basic Grid", padx=10, pady=10)
frame1.pack(padx=10, pady=10, fill=tk.X)

# Creating a 3x3 grid
for row in range(3):
    for col in range(3):
        btn = tk.Button(
            frame1,
            text=f"R{row}C{col}",
            width=10,
            height=2
        )
        btn.grid(row=row, column=col, padx=5, pady=5)

# ===== EXAMPLE 2: Form Layout (Common Use Case) =====
frame2 = tk.LabelFrame(root, text="Example 2: Form Layout", padx=10, pady=10)
frame2.pack(padx=10, pady=10, fill=tk.X)

# Labels in column 0, entries in column 1
tk.Label(frame2, text="Name:").grid(row=0, column=0, sticky=tk.W, pady=5)
tk.Entry(frame2, width=30).grid(row=0, column=1, pady=5)

tk.Label(frame2, text="Email:").grid(row=1, column=0, sticky=tk.W, pady=5)
tk.Entry(frame2, width=30).grid(row=1, column=1, pady=5)

tk.Label(frame2, text="Password:").grid(row=2, column=0, sticky=tk.W, pady=5)
tk.Entry(frame2, show="*", width=30).grid(row=2, column=1, pady=5)

# Button spanning 2 columns
tk.Button(frame2, text="Submit", bg="#3498db", fg="white").grid(
    row=3, column=0, columnspan=2, pady=10, sticky=tk.EW
)

# ===== EXAMPLE 3: Spanning and Sticky =====
frame3 = tk.LabelFrame(root, text="Example 3: Spanning & Sticky", padx=10, pady=10)
frame3.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

tk.Button(frame3, text="Span 2 Columns", bg="lightblue").grid(
    row=0, column=0, columnspan=2, sticky=tk.EW, pady=5
)

tk.Button(frame3, text="Span 2 Rows", bg="lightgreen").grid(
    row=1, column=0, rowspan=2, sticky=tk.NS, padx=5
)

tk.Button(frame3, text="Normal 1").grid(row=1, column=1, sticky=tk.EW, pady=2)
tk.Button(frame3, text="Normal 2").grid(row=2, column=1, sticky=tk.EW, pady=2)

# Sticky examples
tk.Label(frame3, text="Sticky W", bg="yellow").grid(row=3, column=0, sticky=tk.W, pady=5)
tk.Label(frame3, text="Sticky E", bg="orange").grid(row=3, column=1, sticky=tk.E, pady=5)
tk.Label(frame3, text="Sticky EW", bg="pink").grid(row=4, column=0, columnspan=2, sticky=tk.EW, pady=5)

# Configure column weights for responsive layout
frame3.columnconfigure(0, weight=1)
frame3.columnconfigure(1, weight=1)

root.mainloop()
