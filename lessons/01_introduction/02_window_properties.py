"""
Lesson 1: Window Properties and Configuration
==============================================
Exploring different window properties
"""

import tkinter as tk

root = tk.Tk()

# Window title
root.title("Window Properties Demo")

# Window size and position
# Format: "WIDTHxHEIGHT+X_POSITION+Y_POSITION"
# Position is from top-left of screen
root.geometry("500x400+100+100")

# Background color
root.configure(bg="#2c3e50")  # Dark blue (hex color)

# Minimum and maximum size
root.minsize(300, 200)  # Can't make smaller than this
root.maxsize(800, 600)  # Can't make larger than this

# Control resizing (width, height)
# root.resizable(False, False)  # Uncomment to disable resizing
# root.resizable(True, False)   # Uncomment to allow only horizontal resize

# Window transparency (0.0 = invisible, 1.0 = opaque)
root.attributes('-alpha', 0.95)

# Keep window on top of others
# root.attributes('-topmost', True)  # Uncomment to enable

print("Window created successfully!")
print(f"Window size: {root.winfo_width()}x{root.winfo_height()}")

root.mainloop()
