"""
Lesson 10: Image Icons and Buttons
===================================
Creating icons and using images in buttons
"""

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk, ImageDraw
import io

root = tk.Tk()
root.title("Image Icons and Buttons")
root.geometry("700x600")

# ===== EXAMPLE 1: Create Icons Programmatically =====
frame1 = tk.LabelFrame(root, text="Example 1: Programmatic Icons", padx=15, pady=10)
frame1.pack(padx=10, pady=10, fill=tk.X)

icon_display = tk.Frame(frame1)
icon_display.pack()

def create_icon(size, color, shape="circle"):
    """Create a simple icon programmatically"""
    img = Image.new('RGBA', (size, size), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    
    if shape == "circle":
        draw.ellipse([5, 5, size-5, size-5], fill=color, outline="black", width=2)
    elif shape == "square":
        draw.rectangle([5, 5, size-5, size-5], fill=color, outline="black", width=2)
    elif shape == "triangle":
        points = [(size//2, 5), (5, size-5), (size-5, size-5)]
        draw.polygon(points, fill=color, outline="black", width=2)
    
    return ImageTk.PhotoImage(img)

# Create and display icons
icons = {}
shapes = [("circle", "red"), ("square", "blue"), ("triangle", "green")]

for shape, color in shapes:
    icon = create_icon(48, color, shape)
    icons[f"{shape}_{color}"] = icon
    
    label = tk.Label(icon_display, image=icon)
    label.pack(side=tk.LEFT, padx=10)

tk.Label(frame1, text="Icons created programmatically with PIL", 
         font=("Arial", 9, "italic"), fg="gray").pack(pady=5)

# ===== EXAMPLE 2: Image Buttons =====
frame2 = tk.LabelFrame(root, text="Example 2: Buttons with Icons", padx=15, pady=10)
frame2.pack(padx=10, pady=10, fill=tk.X)

def create_button_icon(symbol, size=32, bg_color="lightblue", text_color="darkblue"):
    """Create icon for button"""
    img = Image.new('RGB', (size, size), bg_color)
    draw = ImageDraw.Draw(img)
    
    # Simple text symbol
    font_size = size // 2
    bbox = draw.textbbox((0, 0), symbol, )
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    position = ((size - text_width) // 2, (size - text_height) // 2 - 5)
    draw.text(position, symbol, fill=text_color)
    
    return ImageTk.PhotoImage(img)

result_label = tk.Label(frame2, text="Click the buttons", font=("Arial", 11))
result_label.pack(pady=5)

button_frame = tk.Frame(frame2)
button_frame.pack()

# Create buttons with icons
button_icons = {}
actions = [
    ("✓", "Success", "#2ecc71"),
    ("✗", "Cancel", "#e74c3c"),
    ("i", "Info", "#3498db"),
    ("?", "Help", "#f39c12")
]

for symbol, text, color in actions:
    icon = create_button_icon(symbol, 32, color, "white")
    button_icons[text] = icon
    
    btn = tk.Button(
        button_frame,
        image=icon,
        text=f" {text}",
        compound=tk.LEFT,
        command=lambda t=text: result_label.config(text=f"Clicked: {t}"),
        padx=10,
        pady=5
    )
    btn.pack(side=tk.LEFT, padx=5)

# ===== EXAMPLE 3: Icon Grid =====
frame3 = tk.LabelFrame(root, text="Example 3: Icon Grid/Toolbar", padx=15, pady=10)
frame3.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

def create_tool_icon(tool_name, size=40):
    """Create tool icon with simple shapes"""
    img = Image.new('RGB', (size, size), "white")
    draw = ImageDraw.Draw(img)
    
    if tool_name == "brush":
        draw.ellipse([size//3, 5, 2*size//3, size//2], fill="blue")
        draw.rectangle([size//3, size//2, 2*size//3, size-5], fill="brown")
    elif tool_name == "eraser":
        draw.rectangle([10, 15, size-10, size-5], fill="pink", outline="gray", width=2)
    elif tool_name == "fill":
        draw.polygon([(size//2, 10), (size-10, size-10), (10, size-10)], fill="yellow", outline="black")
    elif tool_name == "text":
        draw.text((size//4, size//4), "A", fill="black")
    elif tool_name == "line":
        draw.line([(10, 10), (size-10, size-10)], fill="black", width=3)
    elif tool_name == "circle":
        draw.ellipse([10, 10, size-10, size-10], outline="blue", width=2)
    elif tool_name == "square":
        draw.rectangle([10, 10, size-10, size-10], outline="red", width=2)
    elif tool_name == "picker":
        colors = ["red", "green", "blue", "yellow"]
        for i, color in enumerate(colors):
            x = 5 + (i % 2) * (size//2)
            y = 5 + (i // 2) * (size//2)
            draw.rectangle([x, y, x+size//2-5, y+size//2-5], fill=color)
    
    return ImageTk.PhotoImage(img)

tool_status = tk.Label(frame3, text="Select a tool", font=("Arial", 11), fg="blue")
tool_status.pack(pady=5)

toolbar = tk.Frame(frame3, bg="lightgray", relief=tk.RAISED, borderwidth=2)
toolbar.pack(pady=5)

tools = ["brush", "eraser", "fill", "text", "line", "circle", "square", "picker"]
tool_icons = {}

for i, tool in enumerate(tools):
    icon = create_tool_icon(tool, 40)
    tool_icons[tool] = icon
    
    btn = tk.Button(
        toolbar,
        image=icon,
        relief=tk.FLAT,
        bg="lightgray",
        activebackground="white",
        command=lambda t=tool: tool_status.config(text=f"Selected: {t.title()}")
    )
    btn.grid(row=i//4, column=i%4, padx=2, pady=2)

# ===== EXAMPLE 4: Dynamic Icon Color Change =====
frame4 = tk.LabelFrame(root, text="Example 4: Dynamic Icons", padx=15, pady=10)
frame4.pack(padx=10, pady=10, fill=tk.X)

dynamic_label = tk.Label(frame4, text="Click to change icon color")
dynamic_label.pack(pady=5)

colors = ["red", "green", "blue", "yellow", "purple", "orange"]
color_index = [0]

def change_icon_color():
    color = colors[color_index[0]]
    icon = create_icon(64, color, "circle")
    dynamic_label.config(image=icon, text="")
    dynamic_label.image = icon
    color_index[0] = (color_index[0] + 1) % len(colors)

change_btn = tk.Button(frame4, text="Change Icon Color", command=change_icon_color,
                      bg="#3498db", fg="white", padx=15, pady=5)
change_btn.pack(pady=5)

# Initialize with first icon
change_icon_color()

root.mainloop()
