"""
Lesson 5: Exercise - Modern Login Form
=======================================
Create a professional-looking login form

TASK: Build a login form with:
1. Modern color scheme
2. Styled labels and entries
3. Professional buttons
4. Consistent spacing
5. Both tk and ttk widgets
6. Hover effects on buttons
"""

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Login")
root.geometry("400x450")

# YOUR CODE HERE
# Create a modern login form

# Color scheme (example)
# BG = "#ecf0f1"
# PRIMARY = "#3498db"
# TEXT = "#2c3e50"

# 1. Set window background


# 2. Create title label


# 3. Create styled frame for form


# 4. Add username field with label and entry


# 5. Add password field with label and entry


# 6. Add "Remember me" checkbox


# 7. Add login button (styled)


# 8. Add "Forgot password?" link


# 9. Add hover effects to button



root.mainloop()

# SOLUTION (uncomment to see answer):
"""
# Color scheme
BG = "#ecf0f1"
PRIMARY = "#3498db"
SECONDARY = "#2ecc71"
TEXT = "#2c3e50"
LIGHT_TEXT = "#7f8c8d"

root.configure(bg=BG)

# Title
title_label = tk.Label(
    root,
    text="Welcome Back!",
    font=("Arial", 24, "bold"),
    fg=TEXT,
    bg=BG
)
title_label.pack(pady=30)

subtitle_label = tk.Label(
    root,
    text="Please login to your account",
    font=("Arial", 11),
    fg=LIGHT_TEXT,
    bg=BG
)
subtitle_label.pack()

# Form frame
form_frame = tk.Frame(root, bg=BG)
form_frame.pack(pady=20, padx=50, fill=tk.BOTH)

# TTK Styles
style = ttk.Style()
style.configure(
    "Login.TEntry",
    fieldbackground="white",
    borderwidth=1
)

# Username
username_label = tk.Label(
    form_frame,
    text="Username",
    font=("Arial", 10, "bold"),
    fg=TEXT,
    bg=BG,
    anchor=tk.W
)
username_label.pack(fill=tk.X, pady=(10, 5))

username_entry = ttk.Entry(form_frame, style="Login.TEntry", font=("Arial", 11))
username_entry.pack(fill=tk.X, ipady=5)

# Password
password_label = tk.Label(
    form_frame,
    text="Password",
    font=("Arial", 10, "bold"),
    fg=TEXT,
    bg=BG,
    anchor=tk.W
)
password_label.pack(fill=tk.X, pady=(15, 5))

password_entry = ttk.Entry(form_frame, style="Login.TEntry", font=("Arial", 11), show="*")
password_entry.pack(fill=tk.X, ipady=5)

# Remember me
remember_var = tk.BooleanVar()
remember_check = ttk.Checkbutton(
    form_frame,
    text="Remember me",
    variable=remember_var
)
remember_check.pack(anchor=tk.W, pady=(10, 0))

# Login button
def login():
    username = username_entry.get()
    password = password_entry.get()
    if username and password:
        result_label.config(text=f"Welcome, {username}!", fg=SECONDARY)
    else:
        result_label.config(text="Please fill all fields", fg="#e74c3c")

login_btn = tk.Button(
    form_frame,
    text="LOGIN",
    font=("Arial", 12, "bold"),
    fg="white",
    bg=PRIMARY,
    relief=tk.FLAT,
    cursor="hand2",
    command=login,
    activebackground="#2980b9",
    activeforeground="white"
)
login_btn.pack(fill=tk.X, pady=(20, 10), ipady=8)

# Hover effect
def on_enter(e):
    login_btn.config(bg="#2980b9")

def on_leave(e):
    login_btn.config(bg=PRIMARY)

login_btn.bind("<Enter>", on_enter)
login_btn.bind("<Leave>", on_leave)

# Forgot password link
forgot_btn = tk.Button(
    form_frame,
    text="Forgot password?",
    font=("Arial", 9, "underline"),
    fg=PRIMARY,
    bg=BG,
    relief=tk.FLAT,
    cursor="hand2",
    activeforeground="#2980b9",
    bd=0
)
forgot_btn.pack()

# Result label
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 11, "bold"),
    bg=BG
)
result_label.pack(pady=10)

# Focus on username entry
username_entry.focus()
"""
