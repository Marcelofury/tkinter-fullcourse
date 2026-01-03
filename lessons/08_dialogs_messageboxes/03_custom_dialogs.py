"""
Lesson 8: Custom Dialogs and Color Chooser
===========================================
Creating custom dialog windows and using color picker
"""

import tkinter as tk
from tkinter import colorchooser, simpledialog, messagebox

root = tk.Tk()
root.title("Custom Dialogs")
root.geometry("600x550")

# ===== COLOR CHOOSER =====
frame1 = tk.LabelFrame(root, text="Color Chooser", padx=20, pady=15)
frame1.pack(padx=20, pady=10, fill=tk.X)

color_display = tk.Label(frame1, text="Selected Color", bg="white", 
                        width=30, height=3, relief=tk.RAISED, borderwidth=2)
color_display.pack(pady=10)

color_label = tk.Label(frame1, text="No color selected", font=("Arial", 10))
color_label.pack()

def choose_color():
    color = colorchooser.askcolor(title="Choose a color", initialcolor="#FF0000")
    if color[1]:  # color = ((r,g,b), "#hex")
        color_display.config(bg=color[1])
        color_label.config(text=f"Selected: {color[1]} | RGB: {color[0]}")

tk.Button(frame1, text="Choose Color", command=choose_color, 
         bg="#3498db", fg="white", width=15).pack(pady=5)

# ===== SIMPLE INPUT DIALOGS =====
frame2 = tk.LabelFrame(root, text="Simple Input Dialogs", padx=20, pady=15)
frame2.pack(padx=20, pady=10, fill=tk.X)

input_result = tk.Label(frame2, text="Enter data using buttons below", 
                       font=("Arial", 10), fg="gray")
input_result.pack(pady=5)

def ask_string():
    name = simpledialog.askstring("Input", "Enter your name:")
    if name:
        input_result.config(text=f"Name: {name}", fg="blue")

def ask_integer():
    age = simpledialog.askinteger("Input", "Enter your age:", 
                                  minvalue=0, maxvalue=150)
    if age is not None:
        input_result.config(text=f"Age: {age}", fg="green")

def ask_float():
    price = simpledialog.askfloat("Input", "Enter price:", 
                                  minvalue=0.0, maxvalue=10000.0)
    if price is not None:
        input_result.config(text=f"Price: ${price:.2f}", fg="orange")

btn_frame = tk.Frame(frame2)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Ask String", command=ask_string, width=12).pack(side=tk.LEFT, padx=3)
tk.Button(btn_frame, text="Ask Integer", command=ask_integer, width=12).pack(side=tk.LEFT, padx=3)
tk.Button(btn_frame, text="Ask Float", command=ask_float, width=12).pack(side=tk.LEFT, padx=3)

# ===== CUSTOM DIALOG 1: Simple Form =====
frame3 = tk.LabelFrame(root, text="Custom Dialog - Simple Form", padx=20, pady=15)
frame3.pack(padx=20, pady=10, fill=tk.X)

def show_simple_form():
    dialog = tk.Toplevel(root)
    dialog.title("User Information")
    dialog.geometry("350x250")
    dialog.transient(root)  # Set parent
    dialog.grab_set()  # Make modal
    
    tk.Label(dialog, text="Enter your information:", 
            font=("Arial", 12, "bold")).pack(pady=15)
    
    # Form fields
    form_frame = tk.Frame(dialog)
    form_frame.pack(pady=10)
    
    tk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky=tk.W, pady=5, padx=5)
    name_entry = tk.Entry(form_frame, width=25)
    name_entry.grid(row=0, column=1, pady=5, padx=5)
    name_entry.focus()
    
    tk.Label(form_frame, text="Email:").grid(row=1, column=0, sticky=tk.W, pady=5, padx=5)
    email_entry = tk.Entry(form_frame, width=25)
    email_entry.grid(row=1, column=1, pady=5, padx=5)
    
    tk.Label(form_frame, text="Age:").grid(row=2, column=0, sticky=tk.W, pady=5, padx=5)
    age_entry = tk.Entry(form_frame, width=25)
    age_entry.grid(row=2, column=1, pady=5, padx=5)
    
    result_storage = {}
    
    def on_submit():
        name = name_entry.get()
        email = email_entry.get()
        age = age_entry.get()
        
        if not name or not email or not age:
            messagebox.showwarning("Incomplete", "Please fill all fields!")
            return
        
        try:
            age_int = int(age)
            if age_int < 0 or age_int > 150:
                raise ValueError()
        except:
            messagebox.showerror("Invalid", "Please enter a valid age!")
            return
        
        result_storage['data'] = {'name': name, 'email': email, 'age': age_int}
        dialog.destroy()
    
    # Buttons
    btn_frame = tk.Frame(dialog)
    btn_frame.pack(pady=15)
    
    tk.Button(btn_frame, text="Submit", command=on_submit, 
             bg="#2ecc71", fg="white", width=10).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="Cancel", command=dialog.destroy, 
             bg="#e74c3c", fg="white", width=10).pack(side=tk.LEFT, padx=5)
    
    dialog.wait_window()
    
    if 'data' in result_storage:
        data = result_storage['data']
        messagebox.showinfo("Success", 
                           f"Submitted:\\n\\nName: {data['name']}\\nEmail: {data['email']}\\nAge: {data['age']}")

tk.Button(frame3, text="Show Form Dialog", command=show_simple_form, 
         bg="#3498db", fg="white", width=20).pack()

# ===== CUSTOM DIALOG 2: Settings =====
frame4 = tk.LabelFrame(root, text="Custom Dialog - Settings", padx=20, pady=15)
frame4.pack(padx=20, pady=10, fill=tk.X)

def show_settings_dialog():
    dialog = tk.Toplevel(root)
    dialog.title("Settings")
    dialog.geometry("400x300")
    dialog.transient(root)
    dialog.grab_set()
    
    tk.Label(dialog, text="Application Settings", 
            font=("Arial", 14, "bold")).pack(pady=15)
    
    settings_frame = tk.Frame(dialog)
    settings_frame.pack(pady=10, fill=tk.BOTH, expand=True)
    
    # Checkboxes
    notifications = tk.BooleanVar(value=True)
    autosave = tk.BooleanVar(value=False)
    darkmode = tk.BooleanVar(value=False)
    
    tk.Checkbutton(settings_frame, text="Enable notifications", 
                  variable=notifications).pack(anchor=tk.W, padx=20, pady=5)
    tk.Checkbutton(settings_frame, text="Auto-save every 5 minutes", 
                  variable=autosave).pack(anchor=tk.W, padx=20, pady=5)
    tk.Checkbutton(settings_frame, text="Dark mode", 
                  variable=darkmode).pack(anchor=tk.W, padx=20, pady=5)
    
    tk.Label(settings_frame, text="\\nTheme:").pack(anchor=tk.W, padx=20)
    theme = tk.StringVar(value="default")
    for t in ["default", "modern", "classic"]:
        tk.Radiobutton(settings_frame, text=t.title(), 
                      variable=theme, value=t).pack(anchor=tk.W, padx=40, pady=2)
    
    def save_settings():
        settings = {
            'notifications': notifications.get(),
            'autosave': autosave.get(),
            'darkmode': darkmode.get(),
            'theme': theme.get()
        }
        messagebox.showinfo("Saved", f"Settings saved:\\n\\n{settings}")
        dialog.destroy()
    
    btn_frame = tk.Frame(dialog)
    btn_frame.pack(pady=15)
    
    tk.Button(btn_frame, text="Save", command=save_settings, 
             bg="#2ecc71", fg="white", width=10).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="Cancel", command=dialog.destroy, 
             width=10).pack(side=tk.LEFT, padx=5)

tk.Button(frame4, text="Show Settings Dialog", command=show_settings_dialog, 
         bg="#9b59b6", fg="white", width=20).pack()

root.mainloop()
