"""
Lesson 6: Common Layout Patterns
=================================
Practical frame layouts for real applications
"""

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Common Layout Patterns")
root.geometry("800x600")

# ===== PATTERN 1: Toolbar + Content =====
# Top toolbar
toolbar = tk.Frame(root, bg="#34495e", height=50)
toolbar.pack(side=tk.TOP, fill=tk.X)
toolbar.pack_propagate(False)  # Maintain fixed height

tk.Label(toolbar, text="🛠️ Toolbar", fg="white", bg="#34495e", 
         font=("Arial", 12, "bold")).pack(side=tk.LEFT, padx=10)

# Toolbar buttons
toolbar_buttons = ["New", "Open", "Save", "Export"]
for btn_text in toolbar_buttons:
    tk.Button(toolbar, text=btn_text, relief=tk.FLAT, bg="#2c3e50", 
             fg="white", padx=10).pack(side=tk.LEFT, padx=2)

# ===== PATTERN 2: Sidebar + Main Content =====
content_area = tk.Frame(root)
content_area.pack(fill=tk.BOTH, expand=True)

# Left sidebar
sidebar = tk.Frame(content_area, bg="#2c3e50", width=200)
sidebar.pack(side=tk.LEFT, fill=tk.Y)
sidebar.pack_propagate(False)  # Maintain fixed width

tk.Label(sidebar, text="📁 Navigation", fg="white", bg="#2c3e50", 
         font=("Arial", 11, "bold"), pady=10).pack(fill=tk.X)

nav_items = ["Dashboard", "Projects", "Settings", "Help"]
for item in nav_items:
    btn = tk.Button(sidebar, text=f"  {item}", bg="#34495e", fg="white", 
                   relief=tk.FLAT, anchor=tk.W, padx=20, pady=10)
    btn.pack(fill=tk.X, pady=2)
    
    # Hover effect
    btn.bind("<Enter>", lambda e: e.widget.config(bg="#3498db"))
    btn.bind("<Leave>", lambda e: e.widget.config(bg="#34495e"))

# Main content area with tabs
main_content = tk.Frame(content_area, bg="white")
main_content.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Header in main content
header = tk.Frame(main_content, bg="#ecf0f1", height=60)
header.pack(fill=tk.X)
header.pack_propagate(False)

tk.Label(header, text="Dashboard", font=("Arial", 16, "bold"), 
         bg="#ecf0f1", fg="#2c3e50").pack(side=tk.LEFT, padx=20, pady=15)

# Content grid (3x2 cards)
content_grid = tk.Frame(main_content, bg="white")
content_grid.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

cards = [
    ("📊 Statistics", "View analytics", "#3498db"),
    ("📝 Tasks", "12 pending", "#2ecc71"),
    ("👥 Users", "145 active", "#e74c3c"),
    ("💰 Revenue", "$12,450", "#f39c12"),
    ("📈 Growth", "+25% this month", "#9b59b6"),
    ("⚙️ Settings", "Configure app", "#34495e")
]

for i, (title, desc, color) in enumerate(cards):
    row = i // 3
    col = i % 3
    
    card = tk.Frame(content_grid, bg=color, relief=tk.RAISED, borderwidth=2)
    card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
    
    tk.Label(card, text=title, font=("Arial", 14, "bold"), 
            bg=color, fg="white").pack(pady=(20, 5))
    tk.Label(card, text=desc, font=("Arial", 10), 
            bg=color, fg="white").pack(pady=(0, 20))

# Make grid responsive
for i in range(3):
    content_grid.columnconfigure(i, weight=1)
for i in range(2):
    content_grid.rowconfigure(i, weight=1)

# ===== PATTERN 3: Bottom Status Bar =====
status_bar = tk.Frame(root, bg="#34495e", height=30)
status_bar.pack(side=tk.BOTTOM, fill=tk.X)
status_bar.pack_propagate(False)

tk.Label(status_bar, text="Ready", fg="white", bg="#34495e", 
         font=("Arial", 9)).pack(side=tk.LEFT, padx=10)
tk.Label(status_bar, text="User: Admin", fg="lightgray", bg="#34495e", 
         font=("Arial", 9)).pack(side=tk.RIGHT, padx=10)

root.mainloop()
