"""
Lesson 7: Basic Menus
======================
Creating menu bars and dropdown menus
"""

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Basic Menus")
root.geometry("600x400")

# Status label to show actions
status_label = tk.Label(root, text="Select a menu item...", font=("Arial", 12), 
                       bg="lightgray", anchor=tk.W, padx=10, pady=5)
status_label.pack(side=tk.BOTTOM, fill=tk.X)

# Main content area
content = tk.Text(root, font=("Arial", 11), wrap=tk.WORD)
content.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
content.insert("1.0", "This is a text editor with menu bar.\n\nTry the menus above!")

# ===== CREATE MENU BAR =====
menubar = tk.Menu(root)
root.config(menu=menubar)

# ===== FILE MENU =====
file_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="File", menu=file_menu)

def new_file():
    content.delete("1.0", tk.END)
    status_label.config(text="New file created")

def open_file():
    status_label.config(text="Open file dialog would appear here")
    messagebox.showinfo("Open", "This would open a file dialog")

def save_file():
    text = content.get("1.0", tk.END)
    status_label.config(text=f"Saved {len(text)} characters")
    messagebox.showinfo("Save", "File saved successfully!")

def exit_app():
    if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
        root.quit()

file_menu.add_command(label="New", accelerator="Ctrl+N", command=new_file)
file_menu.add_command(label="Open...", accelerator="Ctrl+O", command=open_file)
file_menu.add_command(label="Save", accelerator="Ctrl+S", command=save_file)
file_menu.add_command(label="Save As...", accelerator="Ctrl+Shift+S", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", accelerator="Alt+F4", command=exit_app)

# Bind keyboard shortcuts
root.bind("<Control-n>", lambda e: new_file())
root.bind("<Control-o>", lambda e: open_file())
root.bind("<Control-s>", lambda e: save_file())

# ===== EDIT MENU =====
edit_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Edit", menu=edit_menu)

def cut():
    try:
        content.clipboard_clear()
        content.clipboard_append(content.selection_get())
        content.delete(tk.SEL_FIRST, tk.SEL_LAST)
        status_label.config(text="Cut text to clipboard")
    except:
        status_label.config(text="No text selected")

def copy():
    try:
        content.clipboard_clear()
        content.clipboard_append(content.selection_get())
        status_label.config(text="Copied text to clipboard")
    except:
        status_label.config(text="No text selected")

def paste():
    try:
        text = content.clipboard_get()
        content.insert(tk.INSERT, text)
        status_label.config(text="Pasted from clipboard")
    except:
        status_label.config(text="Clipboard is empty")

def select_all():
    content.tag_add(tk.SEL, "1.0", tk.END)
    content.mark_set(tk.INSERT, "1.0")
    content.see(tk.INSERT)
    status_label.config(text="Selected all text")

edit_menu.add_command(label="Cut", accelerator="Ctrl+X", command=cut)
edit_menu.add_command(label="Copy", accelerator="Ctrl+C", command=copy)
edit_menu.add_command(label="Paste", accelerator="Ctrl+V", command=paste)
edit_menu.add_separator()
edit_menu.add_command(label="Select All", accelerator="Ctrl+A", command=select_all)

root.bind("<Control-x>", lambda e: cut())
root.bind("<Control-c>", lambda e: copy())
root.bind("<Control-v>", lambda e: paste())
root.bind("<Control-a>", lambda e: select_all())

# ===== VIEW MENU WITH CHECKBUTTONS =====
view_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="View", menu=view_menu)

show_status = tk.BooleanVar(value=True)
word_wrap = tk.BooleanVar(value=True)

def toggle_statusbar():
    if show_status.get():
        status_label.pack(side=tk.BOTTOM, fill=tk.X)
    else:
        status_label.pack_forget()

def toggle_wordwrap():
    if word_wrap.get():
        content.config(wrap=tk.WORD)
        status_label.config(text="Word wrap enabled")
    else:
        content.config(wrap=tk.NONE)
        status_label.config(text="Word wrap disabled")

view_menu.add_checkbutton(label="Show Status Bar", variable=show_status, 
                         command=toggle_statusbar)
view_menu.add_checkbutton(label="Word Wrap", variable=word_wrap, 
                         command=toggle_wordwrap)
view_menu.add_separator()

# Zoom submenu
zoom_menu = tk.Menu(view_menu, tearoff=0)
view_menu.add_cascade(label="Zoom", menu=zoom_menu)

current_font_size = [11]

def zoom_in():
    current_font_size[0] += 1
    content.config(font=("Arial", current_font_size[0]))
    status_label.config(text=f"Font size: {current_font_size[0]}")

def zoom_out():
    if current_font_size[0] > 6:
        current_font_size[0] -= 1
        content.config(font=("Arial", current_font_size[0]))
        status_label.config(text=f"Font size: {current_font_size[0]}")

def reset_zoom():
    current_font_size[0] = 11
    content.config(font=("Arial", 11))
    status_label.config(text="Zoom reset")

zoom_menu.add_command(label="Zoom In", accelerator="Ctrl++", command=zoom_in)
zoom_menu.add_command(label="Zoom Out", accelerator="Ctrl+-", command=zoom_out)
zoom_menu.add_command(label="Reset Zoom", accelerator="Ctrl+0", command=reset_zoom)

# ===== HELP MENU =====
help_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Help", menu=help_menu)

help_menu.add_command(label="Documentation", 
                     command=lambda: messagebox.showinfo("Help", "Documentation would open here"))
help_menu.add_separator()
help_menu.add_command(label="About", 
                     command=lambda: messagebox.showinfo("About", "Text Editor v1.0\nBuilt with Tkinter"))

root.mainloop()
