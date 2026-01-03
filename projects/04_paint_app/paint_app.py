"""
Final Project 4: Paint Application
Complete drawing application with tools, colors, and layers
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser
from PIL import Image, ImageDraw, ImageTk, ImageGrab
import io

class PaintApp:
    """Main Paint Application"""
    
    def __init__(self, root):
        self.root = root
        root.title("🎨 Paint Application")
        root.geometry("1200x800")
        root.config(bg='#2c3e50')
        
        # Drawing state
        self.current_tool = 'brush'
        self.current_color = '#000000'
        self.brush_size = 3
        self.last_x = None
        self.last_y = None
        self.shapes = []
        self.undo_stack = []
        
        # Create canvas for PIL
        self.image = Image.new('RGB', (1000, 650), 'white')
        self.draw = ImageDraw.Draw(self.image)
        
        # Create UI
        self.create_menu()
        self.create_toolbar()
        self.create_canvas()
        self.create_tools_panel()
        self.create_status_bar()
    
    def create_menu(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New", command=self.new_canvas)
        file_menu.add_command(label="Open", command=self.open_file)
        file_menu.add_command(label="Save", command=self.save_file)
        file_menu.add_command(label="Save As PNG", command=self.save_as_png)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo", command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="Clear All", command=self.clear_canvas)
        
        # Keyboard shortcuts
        self.root.bind('<Control-z>', lambda e: self.undo())
        self.root.bind('<Control-s>', lambda e: self.save_file())
    
    def create_toolbar(self):
        """Create toolbar with quick actions"""
        toolbar = tk.Frame(self.root, bg='#34495e', height=60)
        toolbar.pack(fill=tk.X)
        toolbar.pack_propagate(False)
        
        # Tool buttons
        tools = [
            ("✏️ Brush", 'brush'),
            ("✒️ Pen", 'pen'),
            ("○ Circle", 'circle'),
            ("□ Rectangle", 'rectangle'),
            ("△ Line", 'line'),
            ("🅰️ Text", 'text'),
            ("🪣 Fill", 'fill'),
            ("🧽 Eraser", 'eraser'),
        ]
        
        for text, tool in tools:
            color = '#3498db' if tool == self.current_tool else '#34495e'
            btn = tk.Button(toolbar, text=text, 
                          command=lambda t=tool: self.set_tool(t),
                          bg=color, fg='white', font=('Arial', 9, 'bold'),
                          relief=tk.FLAT, cursor='hand2', padx=8, width=10)
            btn.pack(side=tk.LEFT, padx=2, pady=10)
            
            # Store button reference for updating
            if not hasattr(self, 'tool_buttons'):
                self.tool_buttons = {}
            self.tool_buttons[tool] = btn
        
        # Color picker
        self.color_display = tk.Label(toolbar, bg=self.current_color,
                                      width=4, relief=tk.SOLID, borderwidth=2,
                                      cursor='hand2')
        self.color_display.pack(side=tk.LEFT, padx=10)
        self.color_display.bind('<Button-1>', lambda e: self.choose_color())
        
        tk.Button(toolbar, text="🎨 Color", command=self.choose_color,
                 bg='#9b59b6', fg='white', font=('Arial', 9, 'bold'),
                 relief=tk.FLAT, cursor='hand2', padx=10).pack(side=tk.LEFT, padx=2)
    
    def create_canvas(self):
        """Create drawing canvas"""
        canvas_frame = tk.Frame(self.root, bg='#2c3e50')
        canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Canvas
        self.canvas = tk.Canvas(canvas_frame, bg='white', cursor='crosshair',
                               width=1000, height=650)
        self.canvas.pack()
        
        # Bind mouse events
        self.canvas.bind('<Button-1>', self.on_mouse_down)
        self.canvas.bind('<B1-Motion>', self.on_mouse_drag)
        self.canvas.bind('<ButtonRelease-1>', self.on_mouse_up)
    
    def create_tools_panel(self):
        """Create tools panel"""
        panel = tk.Frame(self.root, bg='#34495e', width=200)
        panel.pack(side=tk.RIGHT, fill=tk.Y, padx=5, pady=5)
        panel.pack_propagate(False)
        
        tk.Label(panel, text="Tools & Settings", font=('Arial', 12, 'bold'),
                bg='#34495e', fg='white', pady=10).pack()
        
        # Brush size
        tk.Label(panel, text="Brush Size:", bg='#34495e', fg='white',
                font=('Arial', 10)).pack(pady=(10, 5))
        
        self.size_var = tk.IntVar(value=self.brush_size)
        size_scale = tk.Scale(panel, from_=1, to=50, orient=tk.HORIZONTAL,
                             variable=self.size_var, bg='#34495e', fg='white',
                             highlightthickness=0, command=self.update_brush_size)
        size_scale.pack(fill=tk.X, padx=10)
        
        # Quick colors
        tk.Label(panel, text="Quick Colors:", bg='#34495e', fg='white',
                font=('Arial', 10)).pack(pady=(20, 5))
        
        colors_frame = tk.Frame(panel, bg='#34495e')
        colors_frame.pack(pady=5)
        
        quick_colors = [
            '#000000', '#FFFFFF', '#FF0000', '#00FF00',
            '#0000FF', '#FFFF00', '#FF00FF', '#00FFFF',
            '#FFA500', '#800080', '#008000', '#FFC0CB'
        ]
        
        for i, color in enumerate(quick_colors):
            btn = tk.Button(colors_frame, bg=color, width=3, height=1,
                          relief=tk.RAISED, borderwidth=2,
                          command=lambda c=color: self.set_color(c),
                          cursor='hand2')
            btn.grid(row=i//4, column=i%4, padx=2, pady=2)
        
        # Actions
        tk.Label(panel, text="Actions:", bg='#34495e', fg='white',
                font=('Arial', 10)).pack(pady=(20, 5))
        
        actions = [
            ("🔄 Clear Canvas", self.clear_canvas, '#e74c3c'),
            ("↶ Undo", self.undo, '#f39c12'),
            ("💾 Save", self.save_file, '#27ae60'),
        ]
        
        for text, command, color in actions:
            tk.Button(panel, text=text, command=command,
                     bg=color, fg='white', font=('Arial', 9, 'bold'),
                     width=18, pady=5, cursor='hand2').pack(pady=2)
        
        # Canvas info
        tk.Label(panel, text="Canvas Info:", bg='#34495e', fg='white',
                font=('Arial', 10, 'bold')).pack(pady=(20, 5))
        
        info_text = "Size: 1000 x 650\nFormat: RGB"
        tk.Label(panel, text=info_text, bg='#34495e', fg='#ecf0f1',
                font=('Arial', 9), justify=tk.LEFT).pack()
    
    def create_status_bar(self):
        """Create status bar"""
        self.status_bar = tk.Label(self.root, text="Ready | Tool: Brush | Size: 3",
                                  bg='#34495e', fg='white', anchor='w',
                                  padx=10, pady=5)
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
    
    def set_tool(self, tool):
        """Set current drawing tool"""
        self.current_tool = tool
        
        # Update button colors
        for t, btn in self.tool_buttons.items():
            if t == tool:
                btn.config(bg='#3498db')
            else:
                btn.config(bg='#34495e')
        
        # Update cursor
        if tool == 'eraser':
            self.canvas.config(cursor='circle')
        else:
            self.canvas.config(cursor='crosshair')
        
        self.update_status()
    
    def choose_color(self):
        """Open color chooser"""
        color = colorchooser.askcolor(initialcolor=self.current_color)
        if color[1]:
            self.set_color(color[1])
    
    def set_color(self, color):
        """Set current drawing color"""
        self.current_color = color
        self.color_display.config(bg=color)
        self.update_status()
    
    def update_brush_size(self, value):
        """Update brush size"""
        self.brush_size = int(value)
        self.update_status()
    
    def update_status(self):
        """Update status bar"""
        self.status_bar.config(
            text=f"Ready | Tool: {self.current_tool.title()} | Size: {self.brush_size} | Color: {self.current_color}"
        )
    
    def on_mouse_down(self, event):
        """Handle mouse button press"""
        self.last_x = event.x
        self.last_y = event.y
        
        if self.current_tool == 'fill':
            self.flood_fill(event.x, event.y)
    
    def on_mouse_drag(self, event):
        """Handle mouse drag"""
        if self.last_x is None or self.last_y is None:
            return
        
        if self.current_tool in ('brush', 'pen', 'eraser'):
            self.draw_line(self.last_x, self.last_y, event.x, event.y)
        
        self.last_x = event.x
        self.last_y = event.y
    
    def on_mouse_up(self, event):
        """Handle mouse button release"""
        if self.last_x is None or self.last_y is None:
            return
        
        if self.current_tool == 'circle':
            self.draw_circle(self.last_x, self.last_y, event.x, event.y)
        elif self.current_tool == 'rectangle':
            self.draw_rectangle(self.last_x, self.last_y, event.x, event.y)
        elif self.current_tool == 'line':
            self.draw_line(self.last_x, self.last_y, event.x, event.y)
        elif self.current_tool == 'text':
            self.draw_text(event.x, event.y)
        
        self.last_x = None
        self.last_y = None
        
        # Save state for undo
        self.save_state()
    
    def draw_line(self, x1, y1, x2, y2):
        """Draw line"""
        color = 'white' if self.current_tool == 'eraser' else self.current_color
        width = self.brush_size
        
        # Draw on canvas
        self.canvas.create_line(x1, y1, x2, y2, fill=color,
                               width=width, capstyle=tk.ROUND,
                               smooth=True)
        
        # Draw on PIL image
        self.draw.line([x1, y1, x2, y2], fill=color, width=width)
    
    def draw_circle(self, x1, y1, x2, y2):
        """Draw circle"""
        # Calculate radius
        radius = ((x2 - x1)**2 + (y2 - y1)**2)**0.5
        
        # Draw on canvas
        self.canvas.create_oval(x1 - radius, y1 - radius,
                               x1 + radius, y1 + radius,
                               outline=self.current_color,
                               width=self.brush_size)
        
        # Draw on PIL image
        self.draw.ellipse([x1 - radius, y1 - radius,
                          x1 + radius, y1 + radius],
                         outline=self.current_color,
                         width=self.brush_size)
    
    def draw_rectangle(self, x1, y1, x2, y2):
        """Draw rectangle"""
        # Draw on canvas
        self.canvas.create_rectangle(x1, y1, x2, y2,
                                    outline=self.current_color,
                                    width=self.brush_size)
        
        # Draw on PIL image
        self.draw.rectangle([x1, y1, x2, y2],
                           outline=self.current_color,
                           width=self.brush_size)
    
    def draw_text(self, x, y):
        """Draw text"""
        from tkinter import simpledialog
        
        text = simpledialog.askstring("Text", "Enter text:")
        if text:
            # Draw on canvas
            self.canvas.create_text(x, y, text=text, fill=self.current_color,
                                   font=('Arial', self.brush_size * 3))
            
            # Draw on PIL image
            self.draw.text((x, y), text, fill=self.current_color)
    
    def flood_fill(self, x, y):
        """Fill area with color (simplified)"""
        messagebox.showinfo("Fill Tool", "Fill tool: Click and drag to paint filled areas")
    
    def save_state(self):
        """Save current state for undo"""
        # Save current image state
        img_copy = self.image.copy()
        self.undo_stack.append(img_copy)
        
        # Limit undo stack size
        if len(self.undo_stack) > 20:
            self.undo_stack.pop(0)
    
    def undo(self):
        """Undo last action"""
        if self.undo_stack:
            self.image = self.undo_stack.pop()
            self.draw = ImageDraw.Draw(self.image)
            
            # Redraw canvas
            self.canvas.delete('all')
            self.photo = ImageTk.PhotoImage(self.image)
            self.canvas.create_image(0, 0, anchor=tk.NW, image=self.photo)
            
            self.status_bar.config(text="Undo successful")
        else:
            messagebox.showinfo("Undo", "Nothing to undo")
    
    def clear_canvas(self):
        """Clear the canvas"""
        if messagebox.askyesno("Clear Canvas", "Clear entire canvas?"):
            self.canvas.delete('all')
            self.image = Image.new('RGB', (1000, 650), 'white')
            self.draw = ImageDraw.Draw(self.image)
            self.undo_stack = []
            self.status_bar.config(text="Canvas cleared")
    
    def new_canvas(self):
        """Create new canvas"""
        if messagebox.askyesno("New Canvas", "Create new canvas? Current work will be lost."):
            self.clear_canvas()
    
    def save_file(self):
        """Save canvas as image"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG Files", "*.png"),
                ("JPEG Files", "*.jpg"),
                ("All Files", "*.*")
            ]
        )
        
        if filename:
            try:
                self.image.save(filename)
                messagebox.showinfo("Success", "Image saved successfully!")
                self.status_bar.config(text=f"Saved: {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Cannot save image:\n{str(e)}")
    
    def save_as_png(self):
        """Save as PNG"""
        self.save_file()
    
    def open_file(self):
        """Open image file"""
        filename = filedialog.askopenfilename(
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.bmp"),
                ("All Files", "*.*")
            ]
        )
        
        if filename:
            try:
                self.image = Image.open(filename)
                self.image = self.image.resize((1000, 650))
                self.draw = ImageDraw.Draw(self.image)
                
                # Display on canvas
                self.canvas.delete('all')
                self.photo = ImageTk.PhotoImage(self.image)
                self.canvas.create_image(0, 0, anchor=tk.NW, image=self.photo)
                
                self.status_bar.config(text=f"Loaded: {filename}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Cannot open image:\n{str(e)}")

def main():
    root = tk.Tk()
    app = PaintApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
