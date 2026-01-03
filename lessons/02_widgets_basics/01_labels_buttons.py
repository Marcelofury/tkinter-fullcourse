"""
Lesson 2: Label and Button Widgets
===================================
The most basic and commonly used widgets
"""

import tkinter as tk

root = tk.Tk()
root.title("Labels and Buttons")
root.geometry("400x300")
root.configure(bg="white")

# ===== LABELS =====
# Simple label
label1 = tk.Label(root, text="Hello, Tkinter!")
label1.pack(pady=10)

# Styled label
label2 = tk.Label(
    root,
    text="Styled Label",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#3498db",
    padx=20,
    pady=10
)
label2.pack(pady=10)

# Label with different relief styles
label3 = tk.Label(
    root,
    text="RAISED Border",
    relief=tk.RAISED,
    borderwidth=3,
    padx=10,
    pady=5
)
label3.pack(pady=5)

# ===== BUTTONS =====
# Function to be called when button is clicked
def on_click():
    print("Button clicked!")
    label4.config(text="Button was clicked!")

# Simple button
button1 = tk.Button(
    root,
    text="Click Me!",
    command=on_click,
    font=("Arial", 12),
    bg="#2ecc71",
    fg="white",
    padx=20,
    pady=10
)
button1.pack(pady=10)

# Label to show button feedback
label4 = tk.Label(root, text="", font=("Arial", 11))
label4.pack(pady=10)

# ===== WIDGET STATE =====
# Button that disables itself when clicked
def disable_me():
    button2.config(state=tk.DISABLED, text="I'm Disabled")

button2 = tk.Button(
    root,
    text="Disable Me",
    command=disable_me,
    bg="#e74c3c",
    fg="white"
)
button2.pack(pady=10)

root.mainloop()
