"""
Lesson 7: Exercise - Complete Text Editor
==========================================
Create a fully functional text editor with menus and toolbar

TASK: Build a text editor with:
1. Menu bar (File, Edit, Format, View, Help)
2. Toolbar with common actions (New, Open, Save, etc.)
3. Formatting toolbar (Font, Size, Bold, Italic)
4. Text area with scrollbar
5. Status bar showing line/column info
6. Context menu (right-click)
7. Working keyboard shortcuts
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog

root = tk.Tk()
root.title("Text Editor")
root.geometry("800x600")

# YOUR CODE HERE
# Create the complete text editor

# 1. Create menu bar with File, Edit, Format, View, Help menus


# 2. Create main toolbar with New, Open, Save, Cut, Copy, Paste buttons


# 3. Create formatting toolbar with font, size, bold, italic, underline


# 4. Create text area with scrollbar


# 5. Create status bar showing line and column numbers


# 6. Create context menu for right-click


# 7. Implement all functions (new, open, save, cut, copy, paste, etc.)


# 8. Bind keyboard shortcuts


root.mainloop()

# SOLUTION (uncomment to see answer):
"""
# Global variables
current_file = None
text_modified = False

# ===== FUNCTIONS =====
def new_file():
    global current_file, text_modified
    if text_modified:
        if not messagebox.askyesno("New File", "Save changes before creating new file?"):
            text_area.delete("1.0", tk.END)
            current_file = None
            text_modified = False
            update_title()
    else:
        text_area.delete("1.0", tk.END)
        current_file = None
        text_modified = False
        update_title()

def open_file():
    global current_file
    filename = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if filename:
        with open(filename, 'r') as file:
            text_area.delete("1.0", tk.END)
            text_area.insert("1.0", file.read())
            current_file = filename
            update_title()

def save_file():
    global current_file
    if current_file:
        with open(current_file, 'w') as file:
            file.write(text_area.get("1.0", tk.END))
        status_label.config(text="File saved")
    else:
        save_as_file()

def save_as_file():
    global current_file
    filename = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if filename:
        with open(filename, 'w') as file:
            file.write(text_area.get("1.0", tk.END))
        current_file = filename
        update_title()
        status_label.config(text="File saved")

def update_title():
    title = "Text Editor"
    if current_file:
        title += f" - {current_file}"
    root.title(title)

def cut():
    text_area.event_generate("<<Cut>>")

def copy():
    text_area.event_generate("<<Copy>>")

def paste():
    text_area.event_generate("<<Paste>>")

def select_all():
    text_area.tag_add(tk.SEL, "1.0", tk.END)

def update_status(event=None):
    line, col = text_area.index(tk.INSERT).split('.')
    status_label.config(text=f"Line: {line} | Column: {col}")

# ===== MENU BAR =====
menubar = tk.Menu(root)
root.config(menu=menubar)

# File menu
file_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", accelerator="Ctrl+N", command=new_file)
file_menu.add_command(label="Open", accelerator="Ctrl+O", command=open_file)
file_menu.add_command(label="Save", accelerator="Ctrl+S", command=save_file)
file_menu.add_command(label="Save As", accelerator="Ctrl+Shift+S", command=save_as_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

# Edit menu
edit_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Edit", menu=edit_menu)
edit_menu.add_command(label="Cut", accelerator="Ctrl+X", command=cut)
edit_menu.add_command(label="Copy", accelerator="Ctrl+C", command=copy)
edit_menu.add_command(label="Paste", accelerator="Ctrl+V", command=paste)
edit_menu.add_separator()
edit_menu.add_command(label="Select All", accelerator="Ctrl+A", command=select_all)

# ===== TOOLBAR =====
toolbar = tk.Frame(root, bg="#34495e", height=40)
toolbar.pack(side=tk.TOP, fill=tk.X)
toolbar.pack_propagate(False)

for text, cmd in [("New", new_file), ("Open", open_file), ("Save", save_file), 
                   ("Cut", cut), ("Copy", copy), ("Paste", paste)]:
    btn = tk.Button(toolbar, text=text, relief=tk.FLAT, bg="#2c3e50", 
                   fg="white", padx=10, command=cmd, cursor="hand2")
    btn.pack(side=tk.LEFT, padx=2, pady=5)

# ===== TEXT AREA =====
text_frame = tk.Frame(root)
text_frame.pack(fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(text_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

text_area = tk.Text(text_frame, yscrollcommand=scrollbar.set, 
                   font=("Arial", 11), wrap=tk.WORD, undo=True)
text_area.pack(fill=tk.BOTH, expand=True)
scrollbar.config(command=text_area.yview)

text_area.bind("<KeyRelease>", update_status)
text_area.bind("<Button-1>", update_status)

# ===== CONTEXT MENU =====
context_menu = tk.Menu(text_area, tearoff=0)
context_menu.add_command(label="Cut", command=cut)
context_menu.add_command(label="Copy", command=copy)
context_menu.add_command(label="Paste", command=paste)

def show_context_menu(event):
    context_menu.post(event.x_root, event.y_root)

text_area.bind("<Button-3>", show_context_menu)

# ===== STATUS BAR =====
status_label = tk.Label(root, text="Line: 1 | Column: 0", anchor=tk.W, 
                       bg="lightgray", relief=tk.SUNKEN, padx=5, pady=2)
status_label.pack(side=tk.BOTTOM, fill=tk.X)

# ===== KEYBOARD SHORTCUTS =====
root.bind("<Control-n>", lambda e: new_file())
root.bind("<Control-o>", lambda e: open_file())
root.bind("<Control-s>", lambda e: save_file())

update_status()
"""
