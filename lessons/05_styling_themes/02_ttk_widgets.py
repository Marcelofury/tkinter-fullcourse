"""
Lesson 5: TTK - Themed Widgets
===============================
Using ttk for modern, styled widgets
"""

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("TTK Themed Widgets")
root.geometry("700x650")

# ===== EXAMPLE 1: Available Themes =====
frame1 = tk.LabelFrame(root, text="Available Themes", padx=10, pady=10)
frame1.pack(padx=10, pady=10, fill=tk.X)

style = ttk.Style()
themes = style.theme_names()

tk.Label(frame1, text=f"Available themes: {', '.join(themes)}", 
         font=("Arial", 10)).pack()

current_theme = tk.StringVar(value=style.theme_use())

def change_theme():
    style.theme_use(current_theme.get())

tk.Label(frame1, text="Select theme:", font=("Arial", 10)).pack(pady=5)
theme_combo = ttk.Combobox(frame1, textvariable=current_theme, values=themes, 
                          state="readonly", width=20)
theme_combo.pack()
ttk.Button(frame1, text="Apply Theme", command=change_theme).pack(pady=5)

# ===== EXAMPLE 2: TTK vs TK Comparison =====
frame2 = tk.LabelFrame(root, text="TK vs TTK Comparison", padx=10, pady=10)
frame2.pack(padx=10, pady=10, fill=tk.X)

# TK widgets (left)
tk_frame = tk.Frame(frame2)
tk_frame.pack(side=tk.LEFT, padx=20, expand=True)

tk.Label(tk_frame, text="TK Widgets", font=("Arial", 11, "bold")).pack()
tk.Button(tk_frame, text="TK Button").pack(pady=2)
tk.Entry(tk_frame, width=20).pack(pady=2)
tk.Checkbutton(tk_frame, text="TK Checkbox").pack(pady=2)
tk.Radiobutton(tk_frame, text="TK Radio").pack(pady=2)

# TTK widgets (right)
ttk_frame = tk.Frame(frame2)
ttk_frame.pack(side=tk.RIGHT, padx=20, expand=True)

tk.Label(ttk_frame, text="TTK Widgets", font=("Arial", 11, "bold")).pack()
ttk.Button(ttk_frame, text="TTK Button").pack(pady=2)
ttk.Entry(ttk_frame, width=20).pack(pady=2)
ttk.Checkbutton(ttk_frame, text="TTK Checkbox").pack(pady=2)
ttk.Radiobutton(ttk_frame, text="TTK Radio").pack(pady=2)

# ===== EXAMPLE 3: TTK Widgets Showcase =====
frame3 = tk.LabelFrame(root, text="TTK Widgets Showcase", padx=10, pady=10)
frame3.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Combobox
tk.Label(frame3, text="Combobox:", font=("Arial", 10)).pack(anchor=tk.W)
combo = ttk.Combobox(frame3, values=["Option 1", "Option 2", "Option 3"], 
                     state="readonly", width=30)
combo.pack(pady=5)
combo.set("Select an option")

# Progressbar
tk.Label(frame3, text="Progressbar:", font=("Arial", 10)).pack(anchor=tk.W, pady=(10, 0))
progress = ttk.Progressbar(frame3, length=300, mode='determinate', value=60)
progress.pack(pady=5)

# Scale
tk.Label(frame3, text="Scale:", font=("Arial", 10)).pack(anchor=tk.W, pady=(10, 0))
scale = ttk.Scale(frame3, from_=0, to=100, orient=tk.HORIZONTAL, length=300)
scale.set(50)
scale.pack(pady=5)

# Separator
ttk.Separator(frame3, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=10)

# Notebook (Tabs)
tk.Label(frame3, text="Notebook (Tabs):", font=("Arial", 10)).pack(anchor=tk.W)
notebook = ttk.Notebook(frame3)
notebook.pack(fill=tk.BOTH, expand=True, pady=5)

tab1 = ttk.Frame(notebook)
tab2 = ttk.Frame(notebook)
tab3 = ttk.Frame(notebook)

notebook.add(tab1, text="Tab 1")
notebook.add(tab2, text="Tab 2")
notebook.add(tab3, text="Tab 3")

ttk.Label(tab1, text="Content of Tab 1", font=("Arial", 12)).pack(pady=20)
ttk.Label(tab2, text="Content of Tab 2", font=("Arial", 12)).pack(pady=20)
ttk.Label(tab3, text="Content of Tab 3", font=("Arial", 12)).pack(pady=20)

# Treeview (simple example)
frame4 = tk.LabelFrame(root, text="Treeview (Table)", padx=10, pady=10)
frame4.pack(padx=10, pady=10, fill=tk.X)

tree = ttk.Treeview(frame4, columns=("Name", "Age", "City"), show="headings", height=3)
tree.heading("Name", text="Name")
tree.heading("Age", text="Age")
tree.heading("City", text="City")

tree.insert("", tk.END, values=("Alice", "25", "New York"))
tree.insert("", tk.END, values=("Bob", "30", "London"))
tree.insert("", tk.END, values=("Charlie", "35", "Paris"))

tree.pack(fill=tk.X)

root.mainloop()
