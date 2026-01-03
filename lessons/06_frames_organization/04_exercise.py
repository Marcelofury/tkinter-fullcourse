"""
Lesson 6: Exercise - Multi-Section Application
===============================================
Create a complete app layout with multiple sections

TASK: Build an application with:
1. Top toolbar with File, Edit, View buttons
2. Left sidebar with navigation items
3. Main content area showing selected section
4. Right panel showing properties/info
5. Bottom status bar showing status messages

Use frames to organize everything!
"""

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Multi-Section App")
root.geometry("900x600")

# YOUR CODE HERE
# Create the multi-section layout

# 1. Create top toolbar frame
#    - Add menu buttons: File, Edit, View, Help


# 2. Create left sidebar frame (200px wide)
#    - Add navigation items: Home, Projects, Documents, Settings


# 3. Create main content area
#    - Should expand to fill available space
#    - Show different content based on selection


# 4. Create right panel frame (200px wide)
#    - Show properties or info


# 5. Create bottom status bar frame (30px high)
#    - Show status messages and user info


root.mainloop()

# SOLUTION (uncomment to see answer):
"""
# Colors
BG = "#ecf0f1"
DARK_BG = "#34495e"
DARKER_BG = "#2c3e50"
PRIMARY = "#3498db"
TEXT = "#2c3e50"

root.configure(bg=BG)

# ===== 1. TOP TOOLBAR =====
toolbar = tk.Frame(root, bg=DARKER_BG, height=50)
toolbar.pack(side=tk.TOP, fill=tk.X)
toolbar.pack_propagate(False)

tk.Label(toolbar, text="📱 MyApp", font=("Arial", 12, "bold"), 
         fg="white", bg=DARKER_BG).pack(side=tk.LEFT, padx=15)

menu_items = ["File", "Edit", "View", "Help"]
for item in menu_items:
    btn = tk.Button(toolbar, text=item, relief=tk.FLAT, bg=DARK_BG, 
                   fg="white", padx=15, cursor="hand2")
    btn.pack(side=tk.LEFT, padx=2)

# User info
tk.Label(toolbar, text="👤 Admin", fg="lightgray", bg=DARKER_BG, 
         font=("Arial", 9)).pack(side=tk.RIGHT, padx=15)

# ===== MAIN CONTAINER =====
main_container = tk.Frame(root, bg=BG)
main_container.pack(fill=tk.BOTH, expand=True)

# ===== 2. LEFT SIDEBAR =====
sidebar = tk.Frame(main_container, bg=DARK_BG, width=200)
sidebar.pack(side=tk.LEFT, fill=tk.Y)
sidebar.pack_propagate(False)

tk.Label(sidebar, text="Navigation", font=("Arial", 11, "bold"), 
         fg="white", bg=DARK_BG, pady=15).pack(fill=tk.X)

current_section = tk.StringVar(value="Home")

nav_items = [
    ("🏠", "Home"),
    ("📁", "Projects"),
    ("📄", "Documents"),
    ("⚙️", "Settings")
]

def select_section(section):
    current_section.set(section)
    content_label.config(text=f"{section} Section\\n\\nContent for {section} goes here...")
    status_label.config(text=f"Viewing: {section}")

for icon, name in nav_items:
    btn = tk.Button(sidebar, text=f"{icon}  {name}", bg=DARKER_BG, fg="white", 
                   relief=tk.FLAT, anchor=tk.W, padx=20, pady=12,
                   font=("Arial", 10), cursor="hand2",
                   command=lambda n=name: select_section(n))
    btn.pack(fill=tk.X, pady=2, padx=5)
    
    # Hover effect
    def on_enter(e):
        e.widget.config(bg=PRIMARY)
    def on_leave(e):
        e.widget.config(bg=DARKER_BG)
    
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# ===== 3. MAIN CONTENT AREA =====
content_area = tk.Frame(main_container, bg="white")
content_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Content header
content_header = tk.Frame(content_area, bg=BG, height=60)
content_header.pack(fill=tk.X)
content_header.pack_propagate(False)

tk.Label(content_header, text="Main Content", font=("Arial", 16, "bold"), 
         bg=BG, fg=TEXT).pack(side=tk.LEFT, padx=20, pady=15)

# Content body
content_body = tk.Frame(content_area, bg="white")
content_body.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

content_label = tk.Label(content_body, 
                        text="Home Section\\n\\nContent for Home goes here...",
                        font=("Arial", 14), bg="white", fg=TEXT, justify=tk.LEFT)
content_label.pack(anchor=tk.NW)

# ===== 4. RIGHT PANEL =====
right_panel = tk.Frame(main_container, bg=BG, width=200)
right_panel.pack(side=tk.RIGHT, fill=tk.Y)
right_panel.pack_propagate(False)

tk.Label(right_panel, text="Properties", font=("Arial", 11, "bold"), 
         bg=BG, fg=TEXT, pady=15).pack()

properties_frame = tk.LabelFrame(right_panel, text="Info", padx=10, pady=10, bg="white")
properties_frame.pack(fill=tk.X, padx=10, pady=5)

info_items = [
    ("Created:", "Oct 27, 2025"),
    ("Modified:", "Today"),
    ("Size:", "1.2 MB"),
    ("Type:", "Document")
]

for label, value in info_items:
    tk.Label(properties_frame, text=label, font=("Arial", 9, "bold"), 
            bg="white", anchor=tk.W).pack(fill=tk.X)
    tk.Label(properties_frame, text=value, font=("Arial", 9), 
            bg="white", fg="gray", anchor=tk.W).pack(fill=tk.X, pady=(0, 10))

# ===== 5. BOTTOM STATUS BAR =====
status_bar = tk.Frame(root, bg=DARK_BG, height=30)
status_bar.pack(side=tk.BOTTOM, fill=tk.X)
status_bar.pack_propagate(False)

status_label = tk.Label(status_bar, text="Ready", fg="white", bg=DARK_BG, 
                       font=("Arial", 9))
status_label.pack(side=tk.LEFT, padx=10)

tk.Label(status_bar, text="Version 1.0", fg="lightgray", bg=DARK_BG, 
         font=("Arial", 9)).pack(side=tk.RIGHT, padx=10)
"""
