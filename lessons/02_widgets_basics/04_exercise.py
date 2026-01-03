"""
Lesson 2: Exercise - Name Greeter
==================================
Create a simple name greeter application

TASK: Build an app that:
1. Shows a label "Enter your name:"
2. Has an entry box for input
3. Has a button "Greet Me"
4. When clicked, shows "Hello, [name]!" in a label below
"""

import tkinter as tk

root = tk.Tk()
root.title("Name Greeter")
root.geometry("300x200")

# YOUR CODE HERE
# Create the widgets and functionality

def greet():
    # Get the name from entry and update the greeting label
    pass

# 1. Create a label "Enter your name:"


# 2. Create an entry widget


# 3. Create a button that calls the greet function


# 4. Create a label to display the greeting



root.mainloop()

# SOLUTION (uncomment to see answer):
"""
def greet():
    name = name_entry.get()
    if name:
        greeting_label.config(text=f"Hello, {name}!")
    else:
        greeting_label.config(text="Please enter your name!")

prompt_label = tk.Label(root, text="Enter your name:", font=("Arial", 12))
prompt_label.pack(pady=10)

name_entry = tk.Entry(root, width=25, font=("Arial", 11))
name_entry.pack(pady=5)

greet_button = tk.Button(
    root,
    text="Greet Me",
    command=greet,
    bg="#3498db",
    fg="white",
    padx=20,
    pady=5
)
greet_button.pack(pady=10)

greeting_label = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="#2ecc71")
greeting_label.pack(pady=10)
"""
