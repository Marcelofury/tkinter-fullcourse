"""
Lesson 4: Mouse Events
======================
Handling mouse clicks, movement, and interactions
"""

import tkinter as tk

root = tk.Tk()
root.title("Mouse Events")
root.geometry("600x500")

# ===== EXAMPLE 1: Basic Mouse Clicks =====
frame1 = tk.LabelFrame(root, text="Example 1: Mouse Clicks", padx=10, pady=10)
frame1.pack(padx=10, pady=10, fill=tk.X)

status_label1 = tk.Label(frame1, text="Click the buttons below", fg="blue")
status_label1.pack()

def left_click(event):
    status_label1.config(text="Left button clicked!", fg="green")

def right_click(event):
    status_label1.config(text="Right button clicked!", fg="red")

def double_click(event):
    status_label1.config(text="Double clicked!", fg="purple")

btn1 = tk.Button(frame1, text="Left Click Me", width=15)
btn1.bind("<Button-1>", left_click)
btn1.pack(side=tk.LEFT, padx=5)

btn2 = tk.Button(frame1, text="Right Click Me", width=15)
btn2.bind("<Button-3>", right_click)
btn2.pack(side=tk.LEFT, padx=5)

btn3 = tk.Button(frame1, text="Double Click Me", width=15)
btn3.bind("<Double-Button-1>", double_click)
btn3.pack(side=tk.LEFT, padx=5)

# ===== EXAMPLE 2: Mouse Position =====
frame2 = tk.LabelFrame(root, text="Example 2: Mouse Position", padx=10, pady=10)
frame2.pack(padx=10, pady=10, fill=tk.X)

pos_label = tk.Label(frame2, text="Move mouse over the canvas below", font=("Arial", 11))
pos_label.pack()

canvas = tk.Canvas(frame2, bg="lightgray", height=100, width=500)
canvas.pack(pady=5)

def show_position(event):
    pos_label.config(text=f"Position: ({event.x}, {event.y})")
    # Draw a dot at mouse position
    canvas.delete("dot")
    canvas.create_oval(event.x-3, event.y-3, event.x+3, event.y+3, 
                      fill="red", tags="dot")

canvas.bind("<Motion>", show_position)

# ===== EXAMPLE 3: Hover Effects =====
frame3 = tk.LabelFrame(root, text="Example 3: Hover Effects", padx=10, pady=10)
frame3.pack(padx=10, pady=10, fill=tk.X)

def on_enter(event):
    event.widget.config(bg="lightblue", fg="darkblue")

def on_leave(event):
    event.widget.config(bg="SystemButtonFace", fg="black")

hover_label = tk.Label(frame3, text="Hover effects on buttons below")
hover_label.pack()

for i in range(3):
    btn = tk.Button(frame3, text=f"Hover Button {i+1}", width=15)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    btn.pack(side=tk.LEFT, padx=5)

# ===== EXAMPLE 4: Drag to Draw =====
frame4 = tk.LabelFrame(root, text="Example 4: Click and Drag to Draw", padx=10, pady=10)
frame4.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

draw_canvas = tk.Canvas(frame4, bg="white", height=150)
draw_canvas.pack(fill=tk.BOTH, expand=True)

# Track if mouse button is held down
draw_canvas.drawing = False
draw_canvas.last_x = 0
draw_canvas.last_y = 0

def start_draw(event):
    draw_canvas.drawing = True
    draw_canvas.last_x = event.x
    draw_canvas.last_y = event.y

def draw(event):
    if draw_canvas.drawing:
        draw_canvas.create_line(
            draw_canvas.last_x, draw_canvas.last_y,
            event.x, event.y,
            width=3, fill="blue", capstyle=tk.ROUND, smooth=True
        )
        draw_canvas.last_x = event.x
        draw_canvas.last_y = event.y

def stop_draw(event):
    draw_canvas.drawing = False

def clear_canvas(event):
    draw_canvas.delete("all")

draw_canvas.bind("<Button-1>", start_draw)
draw_canvas.bind("<B1-Motion>", draw)
draw_canvas.bind("<ButtonRelease-1>", stop_draw)
draw_canvas.bind("<Button-3>", clear_canvas)  # Right-click to clear

tk.Label(frame4, text="Left-click and drag to draw | Right-click to clear", 
         fg="gray").pack()

root.mainloop()
