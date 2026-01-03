"""
Lesson 1: Exercise
==================
Create a window with specific properties

TASK: Create a window with:
- Title: "My Practice Window"
- Size: 500x400 pixels
- Background color: light blue (#87CEEB)
- Not resizable
- Positioned at x=50, y=50 from screen top-left
"""

import tkinter as tk

# YOUR CODE HERE
# Create the window and set all properties

root = tk.Tk()

# Set window title


# Set window size and position


# Set background color


# Disable resizing


root.mainloop()

# SOLUTION (uncomment to see answer):
"""
root = tk.Tk()
root.title("My Practice Window")
root.geometry("500x400+50+50")
root.configure(bg="#87CEEB")
root.resizable(False, False)
root.mainloop()
"""
