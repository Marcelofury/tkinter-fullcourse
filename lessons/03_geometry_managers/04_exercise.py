"""
Lesson 3: Exercise - Calculator Layout
=======================================
Create a calculator button layout using Grid

TASK: Create a calculator interface with:
- Display entry at top (spanning all 4 columns)
- Number buttons 0-9
- Operation buttons: +, -, *, /
- Equals button and Clear button
- Use a 4x5 grid (or similar)
"""

import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.configure(bg="gray20")

# YOUR CODE HERE
# Create the calculator layout using Grid

# 1. Create display entry (spanning all columns at top)


# 2. Create number buttons (0-9)


# 3. Create operation buttons (+, -, *, /, =, C)


# Hint: Organize like a real calculator:
# [  Display  ]
# [ 7 ][ 8 ][ 9 ][ / ]
# [ 4 ][ 5 ][ 6 ][ * ]
# [ 1 ][ 2 ][ 3 ][ - ]
# [ 0 ][ C ][ = ][ + ]

root.mainloop()

# SOLUTION (uncomment to see answer):
"""
# Display
display = tk.Entry(root, font=("Arial", 20), justify=tk.RIGHT, bg="white")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky=tk.EW)

# Button style
btn_style = {
    "font": ("Arial", 16),
    "width": 5,
    "height": 2,
    "bg": "gray40",
    "fg": "white"
}

# Number and operation buttons
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

for (text, row, col) in buttons:
    if text in ['+', '-', '*', '/', '=']:
        bg_color = "orange"
    elif text == 'C':
        bg_color = "red"
    else:
        bg_color = "gray40"
    
    btn = tk.Button(root, text=text, **btn_style, bg=bg_color)
    btn.grid(row=row, column=col, padx=5, pady=5, sticky=tk.NSEW)

# Configure grid weights for responsive layout
for i in range(4):
    root.columnconfigure(i, weight=1)
for i in range(5):
    root.rowconfigure(i, weight=1)
"""
