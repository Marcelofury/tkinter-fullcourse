"""
Lesson 6: Scrollable Frame
===========================
Creating a frame with scrollbar for long content
"""

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Scrollable Frame")
root.geometry("500x400")

# ===== EXAMPLE 1: Simple Scrollable Frame =====
# Create main container
main_frame = tk.Frame(root)
main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# Create canvas
canvas = tk.Canvas(main_frame, bg="white")
canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Create scrollbar
scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=canvas.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Configure canvas
canvas.configure(yscrollcommand=scrollbar.set)

# Create frame inside canvas
scrollable_frame = tk.Frame(canvas, bg="white")

# Add frame to canvas
canvas_frame = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

# Update scroll region when frame size changes
def on_frame_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

scrollable_frame.bind("<Configure>", on_frame_configure)

# Make frame expand to canvas width
def on_canvas_configure(event):
    canvas.itemconfig(canvas_frame, width=event.width)

canvas.bind("<Configure>", on_canvas_configure)

# Add mouse wheel scrolling
def on_mousewheel(event):
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")

canvas.bind_all("<MouseWheel>", on_mousewheel)

# ===== Add Content to Scrollable Frame =====

# Title
tk.Label(scrollable_frame, text="Scrollable Content Demo", 
         font=("Arial", 16, "bold"), bg="white").pack(pady=10)

# Add many items to demonstrate scrolling
for i in range(30):
    frame = tk.Frame(scrollable_frame, bg="lightgray" if i % 2 == 0 else "white", 
                    relief=tk.RAISED, borderwidth=1)
    frame.pack(fill=tk.X, padx=10, pady=2)
    
    # Item content
    item_container = tk.Frame(frame, bg=frame["bg"])
    item_container.pack(fill=tk.X, padx=10, pady=8)
    
    tk.Label(item_container, text=f"Item {i+1}", font=("Arial", 11, "bold"), 
            bg=frame["bg"], width=10, anchor=tk.W).pack(side=tk.LEFT)
    
    tk.Label(item_container, text=f"This is item number {i+1} in the scrollable list", 
            bg=frame["bg"], anchor=tk.W).pack(side=tk.LEFT, fill=tk.X, expand=True)
    
    # Action buttons
    btn_frame = tk.Frame(item_container, bg=frame["bg"])
    btn_frame.pack(side=tk.RIGHT)
    
    tk.Button(btn_frame, text="View", bg="#3498db", fg="white", 
             relief=tk.FLAT, padx=10, cursor="hand2").pack(side=tk.LEFT, padx=2)
    tk.Button(btn_frame, text="Edit", bg="#2ecc71", fg="white", 
             relief=tk.FLAT, padx=10, cursor="hand2").pack(side=tk.LEFT, padx=2)
    tk.Button(btn_frame, text="Delete", bg="#e74c3c", fg="white", 
             relief=tk.FLAT, padx=10, cursor="hand2").pack(side=tk.LEFT, padx=2)

# Instructions
instruction_frame = tk.Frame(root, bg="#34495e", height=40)
instruction_frame.pack(fill=tk.X)
instruction_frame.pack_propagate(False)

tk.Label(instruction_frame, text="💡 Use mouse wheel or scrollbar to scroll through items", 
         fg="white", bg="#34495e", font=("Arial", 10)).pack(pady=10)

root.mainloop()
