"""
Lesson 2: Checkbutton, Radiobutton, and Other Widgets
======================================================
Selection widgets and more
"""

import tkinter as tk

root = tk.Tk()
root.title("Selection Widgets")
root.geometry("500x500")

# ===== CHECKBUTTONS =====
tk.Label(root, text="Checkbuttons:", font=("Arial", 12, "bold")).pack(pady=5)

# Variables to store checkbox states
check_var1 = tk.BooleanVar()
check_var2 = tk.BooleanVar()
check_var3 = tk.BooleanVar()

check1 = tk.Checkbutton(root, text="Python", variable=check_var1)
check1.pack()

check2 = tk.Checkbutton(root, text="JavaScript", variable=check_var2)
check2.pack()

check3 = tk.Checkbutton(root, text="Java", variable=check_var3)
check3.pack()

def show_selections():
    languages = []
    if check_var1.get():
        languages.append("Python")
    if check_var2.get():
        languages.append("JavaScript")
    if check_var3.get():
        languages.append("Java")
    
    check_result.config(text=f"Selected: {', '.join(languages) if languages else 'None'}")

tk.Button(root, text="Show Selections", command=show_selections).pack(pady=5)
check_result = tk.Label(root, text="")
check_result.pack()

# ===== RADIOBUTTONS =====
tk.Label(root, text="\nRadiobuttons:", font=("Arial", 12, "bold")).pack(pady=5)

# Variable to store the selected radio option
radio_var = tk.StringVar(value="medium")  # Default selection

radio1 = tk.Radiobutton(root, text="Small", variable=radio_var, value="small")
radio1.pack()

radio2 = tk.Radiobutton(root, text="Medium", variable=radio_var, value="medium")
radio2.pack()

radio3 = tk.Radiobutton(root, text="Large", variable=radio_var, value="large")
radio3.pack()

def show_radio_selection():
    radio_result.config(text=f"Selected size: {radio_var.get()}")

tk.Button(root, text="Show Radio Selection", command=show_radio_selection).pack(pady=5)
radio_result = tk.Label(root, text="")
radio_result.pack()

# ===== SCALE (SLIDER) =====
tk.Label(root, text="\nScale (Slider):", font=("Arial", 12, "bold")).pack(pady=5)

def on_scale_change(value):
    scale_label.config(text=f"Value: {value}")

scale = tk.Scale(
    root,
    from_=0,
    to=100,
    orient=tk.HORIZONTAL,
    length=200,
    command=on_scale_change
)
scale.set(50)  # Default value
scale.pack()

scale_label = tk.Label(root, text="Value: 50")
scale_label.pack()

# ===== LISTBOX =====
tk.Label(root, text="\nListbox:", font=("Arial", 12, "bold")).pack(pady=5)

listbox = tk.Listbox(root, height=4, width=30)
listbox.pack()

# Add items to listbox
items = ["Apple", "Banana", "Cherry", "Date", "Elderberry"]
for item in items:
    listbox.insert(tk.END, item)

def show_listbox_selection():
    selection = listbox.curselection()
    if selection:
        index = selection[0]
        value = listbox.get(index)
        list_result.config(text=f"Selected: {value}")

tk.Button(root, text="Show Listbox Selection", command=show_listbox_selection).pack(pady=5)
list_result = tk.Label(root, text="")
list_result.pack()

root.mainloop()
