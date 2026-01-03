"""
Lesson 10: Image Manipulation
==============================
Resizing, rotating, filtering, and editing images
"""

import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageFilter, ImageEnhance, ImageOps
import os

root = tk.Tk()
root.title("Image Manipulation")
root.geometry("900x700")

# Global variables
original_image = None
current_image = None
display_photo = None

# Display area
canvas = tk.Canvas(root, bg="gray20", width=700, height=500)
canvas.pack(padx=10, pady=10)

image_on_canvas = None

def update_display():
    global display_photo, image_on_canvas
    
    if current_image:
        # Resize for display
        display_img = current_image.copy()
        display_img.thumbnail((680, 480), Image.Resampling.LANCZOS)
        display_photo = ImageTk.PhotoImage(display_img)
        
        # Update canvas
        if image_on_canvas:
            canvas.delete(image_on_canvas)
        
        image_on_canvas = canvas.create_image(
            350, 250, image=display_photo, anchor=tk.CENTER
        )

# ===== LOAD IMAGE =====
def load_image():
    global original_image, current_image
    
    file_path = filedialog.askopenfilename(
        title="Select an image",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
    )
    
    if file_path:
        try:
            original_image = Image.open(file_path)
            current_image = original_image.copy()
            update_display()
            status_label.config(
                text=f"Loaded: {os.path.basename(file_path)} | Size: {original_image.size[0]}x{original_image.size[1]}"
            )
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image:\\n{str(e)}")

# ===== TRANSFORMATIONS =====
def rotate_left():
    global current_image
    if current_image:
        current_image = current_image.rotate(90, expand=True)
        update_display()
        status_label.config(text="Rotated 90° left")

def rotate_right():
    global current_image
    if current_image:
        current_image = current_image.rotate(-90, expand=True)
        update_display()
        status_label.config(text="Rotated 90° right")

def flip_horizontal():
    global current_image
    if current_image:
        current_image = ImageOps.mirror(current_image)
        update_display()
        status_label.config(text="Flipped horizontally")

def flip_vertical():
    global current_image
    if current_image:
        current_image = ImageOps.flip(current_image)
        update_display()
        status_label.config(text="Flipped vertically")

# ===== FILTERS =====
def apply_grayscale():
    global current_image
    if current_image:
        current_image = current_image.convert("L").convert("RGB")
        update_display()
        status_label.config(text="Applied grayscale filter")

def apply_blur():
    global current_image
    if current_image:
        current_image = current_image.filter(ImageFilter.BLUR)
        update_display()
        status_label.config(text="Applied blur filter")

def apply_sharpen():
    global current_image
    if current_image:
        current_image = current_image.filter(ImageFilter.SHARPEN)
        update_display()
        status_label.config(text="Applied sharpen filter")

def apply_edge_enhance():
    global current_image
    if current_image:
        current_image = current_image.filter(ImageFilter.EDGE_ENHANCE)
        update_display()
        status_label.config(text="Applied edge enhance filter")

def apply_contour():
    global current_image
    if current_image:
        current_image = current_image.filter(ImageFilter.CONTOUR)
        update_display()
        status_label.config(text="Applied contour filter")

# ===== ADJUSTMENTS =====
def adjust_brightness(factor):
    global current_image
    if current_image:
        enhancer = ImageEnhance.Brightness(current_image)
        current_image = enhancer.enhance(factor)
        update_display()
        status_label.config(text=f"Brightness: {factor}x")

def adjust_contrast(factor):
    global current_image
    if current_image:
        enhancer = ImageEnhance.Contrast(current_image)
        current_image = enhancer.enhance(factor)
        update_display()
        status_label.config(text=f"Contrast: {factor}x")

# ===== RESET & SAVE =====
def reset_image():
    global current_image
    if original_image:
        current_image = original_image.copy()
        update_display()
        status_label.config(text="Reset to original")

def save_image():
    if current_image:
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg"),
                ("All files", "*.*")
            ]
        )
        if file_path:
            try:
                current_image.save(file_path)
                messagebox.showinfo("Success", "Image saved successfully!")
                status_label.config(text=f"Saved to: {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save:\\n{str(e)}")

# ===== TOOLBAR =====
toolbar = tk.Frame(root, bg="#34495e", height=100)
toolbar.pack(fill=tk.X, padx=10, pady=(0, 10))

# File operations
file_frame = tk.LabelFrame(toolbar, text="File", bg="#34495e", fg="white")
file_frame.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.Y)

tk.Button(file_frame, text="Load", command=load_image, width=8).pack(padx=5, pady=2)
tk.Button(file_frame, text="Save", command=save_image, width=8).pack(padx=5, pady=2)
tk.Button(file_frame, text="Reset", command=reset_image, width=8).pack(padx=5, pady=2)

# Transformations
trans_frame = tk.LabelFrame(toolbar, text="Transform", bg="#34495e", fg="white")
trans_frame.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.Y)

tk.Button(trans_frame, text="⟲ Left", command=rotate_left, width=8).pack(padx=5, pady=2)
tk.Button(trans_frame, text="⟳ Right", command=rotate_right, width=8).pack(padx=5, pady=2)
tk.Button(trans_frame, text="↔ Flip H", command=flip_horizontal, width=8).pack(padx=5, pady=2)
tk.Button(trans_frame, text="↕ Flip V", command=flip_vertical, width=8).pack(padx=5, pady=2)

# Filters
filter_frame = tk.LabelFrame(toolbar, text="Filters", bg="#34495e", fg="white")
filter_frame.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.Y)

tk.Button(filter_frame, text="Grayscale", command=apply_grayscale, width=10).pack(padx=5, pady=2)
tk.Button(filter_frame, text="Blur", command=apply_blur, width=10).pack(padx=5, pady=2)
tk.Button(filter_frame, text="Sharpen", command=apply_sharpen, width=10).pack(padx=5, pady=2)
tk.Button(filter_frame, text="Edge", command=apply_edge_enhance, width=10).pack(padx=5, pady=2)

# Adjustments
adjust_frame = tk.LabelFrame(toolbar, text="Adjust", bg="#34495e", fg="white")
adjust_frame.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.Y)

tk.Button(adjust_frame, text="Bright +", command=lambda: adjust_brightness(1.3), width=10).pack(padx=5, pady=2)
tk.Button(adjust_frame, text="Bright -", command=lambda: adjust_brightness(0.7), width=10).pack(padx=5, pady=2)
tk.Button(adjust_frame, text="Contrast +", command=lambda: adjust_contrast(1.3), width=10).pack(padx=5, pady=2)
tk.Button(adjust_frame, text="Contrast -", command=lambda: adjust_contrast(0.7), width=10).pack(padx=5, pady=2)

# Status bar
status_label = tk.Label(root, text="Load an image to begin", anchor=tk.W, 
                       bg="lightgray", padx=10, pady=5, relief=tk.SUNKEN)
status_label.pack(fill=tk.X, padx=10, pady=(0, 10))

root.mainloop()
