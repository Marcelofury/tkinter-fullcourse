"""
Lesson 10: Basic Image Display
===============================
Loading and displaying images with PIL/Pillow

Note: You'll need to install Pillow first:
pip install Pillow
"""

import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

root = tk.Tk()
root.title("Image Display")
root.geometry("800x600")

# ===== EXAMPLE 1: Display Single Image =====
frame1 = tk.LabelFrame(root, text="Example 1: Display Image", padx=10, pady=10)
frame1.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

image_label = tk.Label(frame1, text="No image loaded", bg="lightgray", 
                      width=60, height=15, relief=tk.SUNKEN)
image_label.pack(pady=10)

info_label = tk.Label(frame1, text="", font=("Arial", 9), fg="gray")
info_label.pack()

def load_image():
    file_path = filedialog.askopenfilename(
        title="Select an image",
        filetypes=[
            ("Image files", "*.png *.jpg *.jpeg *.gif *.bmp"),
            ("All files", "*.*")
        ]
    )
    
    if file_path:
        try:
            # Load image
            img = Image.open(file_path)
            
            # Get original size
            original_size = img.size
            
            # Resize to fit display (maintain aspect ratio)
            img.thumbnail((600, 400), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            photo = ImageTk.PhotoImage(img)
            
            # Display
            image_label.config(image=photo, text="")
            image_label.image = photo  # Keep reference!
            
            # Show info
            filename = os.path.basename(file_path)
            info_label.config(
                text=f"File: {filename} | Original: {original_size[0]}x{original_size[1]} | "
                     f"Format: {img.format if hasattr(img, 'format') else 'Unknown'}"
            )
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image:\\n{str(e)}")

tk.Button(frame1, text="Load Image", command=load_image, 
         bg="#3498db", fg="white", padx=20, pady=5).pack(pady=5)

# ===== EXAMPLE 2: Multiple Image Display =====
frame2 = tk.LabelFrame(root, text="Example 2: Image Gallery", padx=10, pady=10)
frame2.pack(padx=10, pady=10, fill=tk.X)

gallery_frame = tk.Frame(frame2)
gallery_frame.pack()

def load_multiple_images():
    # Clear existing images
    for widget in gallery_frame.winfo_children():
        widget.destroy()
    
    file_paths = filedialog.askopenfilenames(
        title="Select images",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
    )
    
    if file_paths:
        for i, file_path in enumerate(file_paths[:5]):  # Limit to 5 images
            try:
                img = Image.open(file_path)
                img.thumbnail((120, 120), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                
                label = tk.Label(gallery_frame, image=photo, relief=tk.RAISED, 
                               borderwidth=2)
                label.image = photo  # Keep reference!
                label.grid(row=0, column=i, padx=5, pady=5)
                
                # Add filename below
                filename = os.path.basename(file_path)
                tk.Label(gallery_frame, text=filename[:15], 
                        font=("Arial", 8)).grid(row=1, column=i)
                
            except Exception as e:
                print(f"Error loading {file_path}: {e}")

tk.Button(frame2, text="Load Multiple Images (Max 5)", 
         command=load_multiple_images, bg="#2ecc71", fg="white", 
         padx=15, pady=5).pack(pady=5)

# ===== EXAMPLE 3: Image in Canvas =====
frame3 = tk.LabelFrame(root, text="Example 3: Image in Canvas", padx=10, pady=10)
frame3.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

canvas = tk.Canvas(frame3, bg="white", width=400, height=200)
canvas.pack(pady=5)

canvas_image_id = None
canvas_photo = None

def load_to_canvas():
    global canvas_image_id, canvas_photo
    
    file_path = filedialog.askopenfilename(
        title="Select an image",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
    )
    
    if file_path:
        try:
            img = Image.open(file_path)
            img.thumbnail((350, 180), Image.Resampling.LANCZOS)
            canvas_photo = ImageTk.PhotoImage(img)
            
            # Remove old image
            if canvas_image_id:
                canvas.delete(canvas_image_id)
            
            # Add new image centered
            canvas_image_id = canvas.create_image(
                200, 100, image=canvas_photo, anchor=tk.CENTER
            )
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image:\\n{str(e)}")

tk.Button(frame3, text="Load to Canvas", command=load_to_canvas, 
         bg="#9b59b6", fg="white", padx=15, pady=5).pack(pady=5)

# Instructions
tk.Label(root, text="💡 Install Pillow: pip install Pillow", 
         font=("Arial", 9, "italic"), fg="gray").pack(pady=5)

root.mainloop()
