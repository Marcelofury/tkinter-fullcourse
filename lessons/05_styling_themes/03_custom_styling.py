"""
Lesson 5: Custom TTK Styling
=============================
Creating custom styles for ttk widgets
"""

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Custom TTK Styling")
root.geometry("600x500")
root.configure(bg="#ecf0f1")

style = ttk.Style()

# ===== EXAMPLE 1: Custom Button Styles =====
frame1 = tk.LabelFrame(root, text="Custom Button Styles", padx=10, pady=10, bg="#ecf0f1")
frame1.pack(padx=10, pady=10, fill=tk.X)

# Primary button style
style.configure(
    "Primary.TButton",
    font=("Arial", 11, "bold"),
    foreground="white",
    background="#3498db",
    borderwidth=0,
    focuscolor="none"
)
style.map(
    "Primary.TButton",
    background=[("active", "#2980b9"), ("disabled", "#bdc3c7")],
    foreground=[("disabled", "#7f8c8d")]
)

# Success button style
style.configure(
    "Success.TButton",
    font=("Arial", 11, "bold"),
    foreground="white",
    background="#2ecc71"
)
style.map(
    "Success.TButton",
    background=[("active", "#27ae60")]
)

# Danger button style
style.configure(
    "Danger.TButton",
    font=("Arial", 11, "bold"),
    foreground="white",
    background="#e74c3c"
)
style.map(
    "Danger.TButton",
    background=[("active", "#c0392b")]
)

ttk.Button(frame1, text="Primary Button", style="Primary.TButton").pack(pady=5)
ttk.Button(frame1, text="Success Button", style="Success.TButton").pack(pady=5)
ttk.Button(frame1, text="Danger Button", style="Danger.TButton").pack(pady=5)

# ===== EXAMPLE 2: Custom Entry Styles =====
frame2 = tk.LabelFrame(root, text="Custom Entry Styles", padx=10, pady=10, bg="#ecf0f1")
frame2.pack(padx=10, pady=10, fill=tk.X)

# Custom entry style
style.configure(
    "Custom.TEntry",
    fieldbackground="white",
    foreground="#2c3e50",
    borderwidth=2,
    relief="solid"
)

tk.Label(frame2, text="Styled Entry:", bg="#ecf0f1", font=("Arial", 10)).pack(anchor=tk.W)
ttk.Entry(frame2, style="Custom.TEntry", width=40).pack(pady=5)

# ===== EXAMPLE 3: Custom Label Styles =====
frame3 = tk.LabelFrame(root, text="Custom Label Styles", padx=10, pady=10, bg="#ecf0f1")
frame3.pack(padx=10, pady=10, fill=tk.X)

# Title style
style.configure(
    "Title.TLabel",
    font=("Arial", 16, "bold"),
    foreground="#2c3e50",
    background="#ecf0f1"
)

# Subtitle style
style.configure(
    "Subtitle.TLabel",
    font=("Arial", 12),
    foreground="#7f8c8d",
    background="#ecf0f1"
)

ttk.Label(frame3, text="This is a Title", style="Title.TLabel").pack()
ttk.Label(frame3, text="This is a subtitle", style="Subtitle.TLabel").pack()

# ===== EXAMPLE 4: Custom Progressbar =====
frame4 = tk.LabelFrame(root, text="Custom Progressbar", padx=10, pady=10, bg="#ecf0f1")
frame4.pack(padx=10, pady=10, fill=tk.X)

# Custom progressbar style
style.configure(
    "Custom.Horizontal.TProgressbar",
    troughcolor="#ecf0f1",
    background="#2ecc71",
    bordercolor="#2c3e50",
    lightcolor="#2ecc71",
    darkcolor="#27ae60"
)

progress = ttk.Progressbar(
    frame4,
    style="Custom.Horizontal.TProgressbar",
    length=400,
    mode='determinate',
    value=75
)
progress.pack(pady=10)

# ===== EXAMPLE 5: Complete Styled Form =====
frame5 = tk.LabelFrame(root, text="Complete Styled Form", padx=20, pady=20, bg="#ecf0f1")
frame5.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Form style
style.configure(
    "Form.TLabel",
    font=("Arial", 10),
    background="#ecf0f1",
    foreground="#2c3e50"
)

style.configure(
    "Form.TEntry",
    fieldbackground="white",
    borderwidth=1
)

# Form fields
fields = ["Name:", "Email:", "Password:"]
for i, field in enumerate(fields):
    ttk.Label(frame5, text=field, style="Form.TLabel").grid(
        row=i, column=0, sticky=tk.W, pady=5
    )
    if "Password" in field:
        entry = ttk.Entry(frame5, style="Form.TEntry", width=30, show="*")
    else:
        entry = ttk.Entry(frame5, style="Form.TEntry", width=30)
    entry.grid(row=i, column=1, padx=10, pady=5)

# Submit button
ttk.Button(
    frame5,
    text="Submit",
    style="Primary.TButton"
).grid(row=3, column=0, columnspan=2, pady=15)

root.mainloop()
