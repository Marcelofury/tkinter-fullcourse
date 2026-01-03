"""
Lesson 4: Exercise - Interactive Drawing App
=============================================
Create an interactive drawing application

TASK: Build a drawing app that:
1. Allows click-and-drag to draw on canvas
2. Shows mouse coordinates in real-time
3. Has color selection buttons
4. Has a clear button
5. Right-click to erase
6. Shows number of strokes drawn
"""

import tkinter as tk

root = tk.Tk()
root.title("Drawing App")
root.geometry("700x600")

# YOUR CODE HERE
# Create the drawing application

# Variables to track drawing state
# drawing = False
# current_color = "black"
# stroke_count = 0

# 1. Create status label showing coordinates


# 2. Create canvas for drawing


# 3. Create color selection buttons


# 4. Create clear button


# 5. Implement drawing functions:
#    - start_draw (Button-1)
#    - draw (B1-Motion)
#    - stop_draw (ButtonRelease-1)
#    - erase (Button-3 for right-click)


# 6. Bind events to canvas


root.mainloop()

# SOLUTION (uncomment to see answer):
"""
# State variables
drawing = False
current_color = "black"
stroke_count = [0]
last_x = 0
last_y = 0

# Status label
status_label = tk.Label(root, text="Mouse: (0, 0) | Strokes: 0 | Color: Black", 
                       font=("Arial", 11), bg="lightgray", anchor=tk.W)
status_label.pack(fill=tk.X)

# Canvas
canvas = tk.Canvas(root, bg="white")
canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

# Control frame
control_frame = tk.Frame(root, bg="lightgray", height=60)
control_frame.pack(fill=tk.X, padx=5, pady=5)
control_frame.pack_propagate(False)

# Color buttons
tk.Label(control_frame, text="Color:", bg="lightgray", font=("Arial", 10)).pack(side=tk.LEFT, padx=5)

colors = ["black", "red", "blue", "green", "yellow", "orange", "purple"]

def select_color(color):
    global current_color
    current_color = color
    update_status()

for color in colors:
    btn = tk.Button(
        control_frame,
        text="  ",
        bg=color,
        width=2,
        command=lambda c=color: select_color(c)
    )
    btn.pack(side=tk.LEFT, padx=2)

# Clear button
def clear_canvas():
    canvas.delete("all")
    stroke_count[0] = 0
    update_status()

tk.Button(
    control_frame,
    text="Clear",
    command=clear_canvas,
    bg="red",
    fg="white",
    width=8
).pack(side=tk.RIGHT, padx=5)

# Drawing functions
def update_status(event=None):
    x = event.x if event else 0
    y = event.y if event else 0
    status_label.config(
        text=f"Mouse: ({x}, {y}) | Strokes: {stroke_count[0]} | Color: {current_color.title()}"
    )

def start_draw(event):
    global drawing, last_x, last_y
    drawing = True
    last_x = event.x
    last_y = event.y
    stroke_count[0] += 1
    update_status(event)

def draw(event):
    global last_x, last_y
    if drawing:
        canvas.create_line(
            last_x, last_y, event.x, event.y,
            width=3, fill=current_color, capstyle=tk.ROUND, smooth=True
        )
        last_x = event.x
        last_y = event.y
        update_status(event)

def stop_draw(event):
    global drawing
    drawing = False

def erase(event):
    x, y = event.x, event.y
    items = canvas.find_overlapping(x-5, y-5, x+5, y+5)
    for item in items:
        canvas.delete(item)
    update_status(event)

def show_coordinates(event):
    update_status(event)

# Bind events
canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", stop_draw)
canvas.bind("<Button-3>", erase)
canvas.bind("<Motion>", show_coordinates)
"""
