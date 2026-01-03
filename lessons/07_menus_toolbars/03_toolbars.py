"""
Lesson 7: Toolbars
==================
Creating toolbars for quick access to common actions
"""

import tkinter as tk
from tkinter import messagebox, font

root = tk.Tk()
root.title("Toolbars")
root.geometry("700x500")

# Status bar
status_bar = tk.Label(root, text="Ready", anchor=tk.W, bg="lightgray", 
                     font=("Arial", 9), relief=tk.SUNKEN, padx=5, pady=2)
status_bar.pack(side=tk.BOTTOM, fill=tk.X)

# ===== TOOLBAR 1: Basic Text Toolbar =====
toolbar = tk.Frame(root, bg="#34495e", height=40, relief=tk.RAISED, borderwidth=1)
toolbar.pack(side=tk.TOP, fill=tk.X)
toolbar.pack_propagate(False)

def toolbar_action(action):
    status_bar.config(text=f"Action: {action}")
    messagebox.showinfo("Toolbar", f"You clicked: {action}")

# Basic toolbar buttons
buttons = ["New", "Open", "Save", "Print"]
for btn_text in buttons:
    btn = tk.Button(
        toolbar,
        text=btn_text,
        relief=tk.FLAT,
        bg="#2c3e50",
        fg="white",
        padx=15,
        pady=5,
        cursor="hand2",
        command=lambda t=btn_text: toolbar_action(t)
    )
    btn.pack(side=tk.LEFT, padx=2, pady=5)
    
    # Hover effect
    btn.bind("<Enter>", lambda e: e.widget.config(bg="#3498db"))
    btn.bind("<Leave>", lambda e: e.widget.config(bg="#2c3e50"))

# Separator
ttk_style_sep = tk.Frame(toolbar, bg="gray", width=2)
ttk_style_sep.pack(side=tk.LEFT, fill=tk.Y, padx=5, pady=5)

# More buttons
for btn_text in ["Undo", "Redo"]:
    btn = tk.Button(
        toolbar,
        text=btn_text,
        relief=tk.FLAT,
        bg="#2c3e50",
        fg="white",
        padx=15,
        pady=5,
        cursor="hand2",
        command=lambda t=btn_text: toolbar_action(t)
    )
    btn.pack(side=tk.LEFT, padx=2, pady=5)
    btn.bind("<Enter>", lambda e: e.widget.config(bg="#3498db"))
    btn.bind("<Leave>", lambda e: e.widget.config(bg="#2c3e50"))

# ===== TOOLBAR 2: Formatting Toolbar =====
format_toolbar = tk.Frame(root, bg="#ecf0f1", height=50, relief=tk.RAISED, borderwidth=1)
format_toolbar.pack(side=tk.TOP, fill=tk.X)
format_toolbar.pack_propagate(False)

tk.Label(format_toolbar, text="Format:", bg="#ecf0f1", font=("Arial", 9)).pack(side=tk.LEFT, padx=10)

# Font family dropdown
from tkinter import ttk
font_var = tk.StringVar(value="Arial")
font_combo = ttk.Combobox(format_toolbar, textvariable=font_var, 
                         values=["Arial", "Courier", "Times", "Helvetica"], 
                         state="readonly", width=12)
font_combo.pack(side=tk.LEFT, padx=5)

# Font size dropdown
size_var = tk.StringVar(value="11")
size_combo = ttk.Combobox(format_toolbar, textvariable=size_var,
                         values=["8", "10", "11", "12", "14", "16", "18", "20", "24"],
                         state="readonly", width=5)
size_combo.pack(side=tk.LEFT, padx=5)

# Separator
tk.Frame(format_toolbar, bg="gray", width=2).pack(side=tk.LEFT, fill=tk.Y, padx=5, pady=5)

# Style buttons (Bold, Italic, Underline)
current_styles = {"bold": False, "italic": False, "underline": False}

def toggle_style(style_name, button):
    current_styles[style_name] = not current_styles[style_name]
    if current_styles[style_name]:
        button.config(relief=tk.SUNKEN, bg="#3498db")
    else:
        button.config(relief=tk.FLAT, bg="#bdc3c7")
    
    # Update text widget font
    update_text_font()
    status_bar.config(text=f"{'Enabled' if current_styles[style_name] else 'Disabled'} {style_name}")

bold_btn = tk.Button(format_toolbar, text="B", font=("Arial", 11, "bold"),
                    width=3, relief=tk.FLAT, bg="#bdc3c7", cursor="hand2")
bold_btn.pack(side=tk.LEFT, padx=2)
bold_btn.config(command=lambda: toggle_style("bold", bold_btn))

italic_btn = tk.Button(format_toolbar, text="I", font=("Arial", 11, "italic"),
                      width=3, relief=tk.FLAT, bg="#bdc3c7", cursor="hand2")
italic_btn.pack(side=tk.LEFT, padx=2)
italic_btn.config(command=lambda: toggle_style("italic", italic_btn))

underline_btn = tk.Button(format_toolbar, text="U", font=("Arial", 11, "underline"),
                         width=3, relief=tk.FLAT, bg="#bdc3c7", cursor="hand2")
underline_btn.pack(side=tk.LEFT, padx=2)
underline_btn.config(command=lambda: toggle_style("underline", underline_btn))

# Separator
tk.Frame(format_toolbar, bg="gray", width=2).pack(side=tk.LEFT, fill=tk.Y, padx=5, pady=5)

# Alignment buttons
alignment_var = tk.StringVar(value="left")

def set_alignment(align):
    alignment_var.set(align)
    text_area.tag_configure("align", justify=align)
    text_area.tag_add("align", "1.0", tk.END)
    status_bar.config(text=f"Alignment: {align}")

for align, symbol in [("left", "≡"), ("center", "≡"), ("right", "≡")]:
    btn = tk.Button(format_toolbar, text=symbol, width=3, relief=tk.FLAT,
                   bg="#bdc3c7", cursor="hand2",
                   command=lambda a=align: set_alignment(a))
    btn.pack(side=tk.LEFT, padx=2)

# ===== MAIN TEXT AREA =====
text_area = tk.Text(root, font=("Arial", 11), wrap=tk.WORD)
text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
text_area.insert("1.0", "Try the toolbar buttons above!\n\nChange font, size, and styling.")

def update_text_font():
    family = font_var.get()
    size = int(size_var.get())
    
    style_string = ""
    if current_styles["bold"]:
        style_string += "bold "
    if current_styles["italic"]:
        style_string += "italic "
    if current_styles["underline"]:
        style_string += "underline"
    
    style_string = style_string.strip()
    
    if style_string:
        text_area.config(font=(family, size, style_string))
    else:
        text_area.config(font=(family, size))

# Bind combo changes
font_combo.bind("<<ComboboxSelected>>", lambda e: update_text_font())
size_combo.bind("<<ComboboxSelected>>", lambda e: update_text_font())

root.mainloop()
