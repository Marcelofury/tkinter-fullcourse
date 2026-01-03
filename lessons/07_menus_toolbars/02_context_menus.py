"""
Lesson 7: Context Menus (Right-Click Menus)
============================================
Creating popup menus that appear on right-click
"""

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Context Menus")
root.geometry("600x400")

# ===== EXAMPLE 1: Text Area with Context Menu =====
frame1 = tk.LabelFrame(root, text="Text Area with Right-Click Menu", 
                      padx=10, pady=10)
frame1.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

text_widget = tk.Text(frame1, height=8, font=("Arial", 11), wrap=tk.WORD)
text_widget.pack(fill=tk.BOTH, expand=True)
text_widget.insert("1.0", "Right-click on this text to see the context menu!\n\nYou can select text and use Cut, Copy, Paste commands.")

# Create context menu for text widget
text_context_menu = tk.Menu(text_widget, tearoff=0)

def cut_text():
    try:
        text_widget.clipboard_clear()
        text_widget.clipboard_append(text_widget.selection_get())
        text_widget.delete(tk.SEL_FIRST, tk.SEL_LAST)
    except:
        pass

def copy_text():
    try:
        text_widget.clipboard_clear()
        text_widget.clipboard_append(text_widget.selection_get())
    except:
        pass

def paste_text():
    try:
        text_widget.insert(tk.INSERT, text_widget.clipboard_get())
    except:
        pass

text_context_menu.add_command(label="Cut", accelerator="Ctrl+X", command=cut_text)
text_context_menu.add_command(label="Copy", accelerator="Ctrl+C", command=copy_text)
text_context_menu.add_command(label="Paste", accelerator="Ctrl+V", command=paste_text)
text_context_menu.add_separator()
text_context_menu.add_command(label="Select All", 
                             command=lambda: text_widget.tag_add(tk.SEL, "1.0", tk.END))
text_context_menu.add_command(label="Clear", 
                             command=lambda: text_widget.delete("1.0", tk.END))

def show_text_context_menu(event):
    text_context_menu.post(event.x_root, event.y_root)

text_widget.bind("<Button-3>", show_text_context_menu)

# ===== EXAMPLE 2: Listbox with Context Menu =====
frame2 = tk.LabelFrame(root, text="List with Item-Specific Menu", 
                      padx=10, pady=10)
frame2.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

tk.Label(frame2, text="Right-click on items:", font=("Arial", 10)).pack(anchor=tk.W)

listbox = tk.Listbox(frame2, height=6, font=("Arial", 10))
listbox.pack(fill=tk.BOTH, expand=True)

# Add sample items
items = ["Apple", "Banana", "Cherry", "Date", "Elderberry", "Fig"]
for item in items:
    listbox.insert(tk.END, item)

# Create context menu for listbox
list_context_menu = tk.Menu(listbox, tearoff=0)

def view_item():
    try:
        selection = listbox.curselection()
        if selection:
            item = listbox.get(selection[0])
            messagebox.showinfo("View", f"Viewing: {item}")
    except:
        pass

def edit_item():
    try:
        selection = listbox.curselection()
        if selection:
            item = listbox.get(selection[0])
            messagebox.showinfo("Edit", f"Editing: {item}")
    except:
        pass

def delete_item():
    try:
        selection = listbox.curselection()
        if selection:
            listbox.delete(selection[0])
    except:
        pass

def add_item():
    new_item = f"New Item {listbox.size() + 1}"
    listbox.insert(tk.END, new_item)

list_context_menu.add_command(label="View", command=view_item)
list_context_menu.add_command(label="Edit", command=edit_item)
list_context_menu.add_separator()
list_context_menu.add_command(label="Add New Item", command=add_item)
list_context_menu.add_command(label="Delete", command=delete_item)

def show_list_context_menu(event):
    # Select item under cursor
    index = listbox.nearest(event.y)
    listbox.selection_clear(0, tk.END)
    listbox.selection_set(index)
    list_context_menu.post(event.x_root, event.y_root)

listbox.bind("<Button-3>", show_list_context_menu)

# ===== EXAMPLE 3: Canvas with Position-Aware Menu =====
frame3 = tk.LabelFrame(root, text="Canvas with Position-Aware Menu", 
                      padx=10, pady=10)
frame3.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

canvas = tk.Canvas(frame3, bg="white", height=100)
canvas.pack(fill=tk.BOTH, expand=True)

# Store click position
click_pos = [0, 0]

# Create context menu for canvas
canvas_context_menu = tk.Menu(canvas, tearoff=0)

def draw_circle():
    x, y = click_pos
    canvas.create_oval(x-20, y-20, x+20, y+20, fill="blue", outline="darkblue", width=2)

def draw_rectangle():
    x, y = click_pos
    canvas.create_rectangle(x-20, y-20, x+20, y+20, fill="red", outline="darkred", width=2)

def draw_text():
    x, y = click_pos
    canvas.create_text(x, y, text="Text", font=("Arial", 12, "bold"))

def clear_canvas():
    canvas.delete("all")

canvas_context_menu.add_command(label="Draw Circle Here", command=draw_circle)
canvas_context_menu.add_command(label="Draw Rectangle Here", command=draw_rectangle)
canvas_context_menu.add_command(label="Add Text Here", command=draw_text)
canvas_context_menu.add_separator()
canvas_context_menu.add_command(label="Clear All", command=clear_canvas)

def show_canvas_context_menu(event):
    click_pos[0] = event.x
    click_pos[1] = event.y
    canvas_context_menu.post(event.x_root, event.y_root)

canvas.bind("<Button-3>", show_canvas_context_menu)

tk.Label(frame3, text="Right-click on canvas to draw shapes", 
         fg="gray", font=("Arial", 9, "italic")).pack()

root.mainloop()
