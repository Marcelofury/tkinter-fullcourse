"""
Lesson 1: Your First Tkinter Window
====================================
This is the simplest Tkinter program - just a window!
"""

import tkinter as tk

# Create the main application window
root = tk.Tk()

# Set the window title (appears in title bar)
root.title("My First Tkinter App")

# Set the window size: "widthxheight" (note: lowercase 'x')
root.geometry("400x300")

# Set background color
root.configure(bg="lightblue")

# Start the event loop - this keeps the window open
# The program will wait here for user interactions
root.mainloop()

# Note: Code after mainloop() won't run until window is closed
print("Window was closed!")
