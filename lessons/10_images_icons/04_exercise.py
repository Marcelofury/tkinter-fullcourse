"""
Lesson 10: Exercise - Complete Image Viewer
============================================
Create a feature-rich image viewer application

TASK: Build an image viewer with:
1. File menu to open images
2. Display image in canvas with zoom controls
3. Navigation (prev/next) for multiple images
4. Rotation buttons (left/right)
5. Flip buttons (horizontal/vertical)
6. Filter buttons (grayscale, blur, sharpen)
7. Save edited image
8. Image information display
9. Thumbnail preview panel

This combines all concepts from Lesson 10!
"""

import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageFilter, ImageOps
import os

root = tk.Tk()
root.title("Image Viewer Pro")
root.geometry("1000x700")

# Global variables
images_list = []
current_index = 0
original_image = None
current_image = None
zoom_level = 1.0

# YOUR CODE HERE
# Build the complete image viewer

# Implement these functions:
# - load_images() - Open file dialog and load images
# - show_image(index) - Display image at index
# - prev_image() / next_image() - Navigate
# - zoom_in() / zoom_out() - Zoom controls
# - rotate_left() / rotate_right() - Rotation
# - flip_horizontal() / flip_vertical() - Flipping
# - apply_filter(filter_type) - Apply filters
# - save_image() - Save current image
# - update_info() - Update image information

root.mainloop()

# This is a comprehensive exercise that tests everything you've learned!
# Try building it yourself first, then check the solution below if needed.

# PARTIAL SOLUTION STRUCTURE (implement the details):
"""
# Menu bar
menubar = tk.Menu(root)
root.config(menu=menubar)

file_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="Open Images", command=load_images)
file_menu.add_command(label="Save As", command=save_image)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

# Toolbar
toolbar = tk.Frame(root, bg="#34495e", height=50)
toolbar.pack(side=tk.TOP, fill=tk.X)

# Add toolbar buttons for actions

# Main canvas for image display
canvas = tk.Canvas(root, bg="gray20")
canvas.pack(fill=tk.BOTH, expand=True)

# Side panel for thumbnails
side_panel = tk.Frame(root, bg="lightgray", width=150)
side_panel.pack(side=tk.RIGHT, fill=tk.Y)

# Status bar
status_bar = tk.Label(root, text="Ready", anchor=tk.W, bg="lightgray")
status_bar.pack(side=tk.BOTTOM, fill=tk.X)

# Implement all the functions...
"""
