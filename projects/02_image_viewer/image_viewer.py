"""
Final Project 2: Image Viewer & Editor
Advanced image viewer with editing capabilities
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser
from PIL import Image, ImageTk, ImageEnhance, ImageFilter, ImageDraw, ImageFont
import os

class ImageEditor:
    """Main Image Editor Application"""
    
    def __init__(self, root):
        self.root = root
        root.title("🖼️ Image Viewer & Editor")
        root.geometry("1000x700")
        root.config(bg='#2c3e50')
        
        # Image data
        self.original_image = None
        self.current_image = None
        self.display_image = None
        self.photo = None
        self.current_file = None
        self.zoom_level = 1.0
        self.rotation = 0
        
        # History for undo
        self.history = []
        self.history_index = -1
        
        # Create UI
        self.create_menu()
        self.create_toolbar()
        self.create_canvas()
        self.create_sidebar()
        self.create_status_bar()
    
    def create_menu(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open", command=self.open_image, accelerator="Ctrl+O")
        file_menu.add_command(label="Save", command=self.save_image, accelerator="Ctrl+S")
        file_menu.add_command(label="Save As", command=self.save_as)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo", command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="Reset", command=self.reset_image)
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Zoom In", command=self.zoom_in, accelerator="Ctrl++")
        view_menu.add_command(label="Zoom Out", command=self.zoom_out, accelerator="Ctrl+-")
        view_menu.add_command(label="Fit to Window", command=self.fit_to_window)
        
        # Keyboard shortcuts
        self.root.bind('<Control-o>', lambda e: self.open_image())
        self.root.bind('<Control-s>', lambda e: self.save_image())
        self.root.bind('<Control-z>', lambda e: self.undo())
        self.root.bind('<Control-plus>', lambda e: self.zoom_in())
        self.root.bind('<Control-minus>', lambda e: self.zoom_out())
    
    def create_toolbar(self):
        """Create toolbar with quick actions"""
        toolbar = tk.Frame(self.root, bg='#34495e', height=50)
        toolbar.pack(fill=tk.X)
        toolbar.pack_propagate(False)
        
        buttons = [
            ("📁 Open", self.open_image, '#3498db'),
            ("💾 Save", self.save_image, '#27ae60'),
            ("↶ Rotate Left", lambda: self.rotate_image(-90), '#e67e22'),
            ("↷ Rotate Right", lambda: self.rotate_image(90), '#e67e22'),
            ("⬌ Flip H", lambda: self.flip_image('horizontal'), '#9b59b6'),
            ("⬍ Flip V", lambda: self.flip_image('vertical'), '#9b59b6'),
            ("🔄 Reset", self.reset_image, '#e74c3c'),
        ]
        
        for text, command, color in buttons:
            tk.Button(toolbar, text=text, command=command,
                     bg=color, fg='white', font=('Arial', 9, 'bold'),
                     relief=tk.FLAT, cursor='hand2', padx=10).pack(
                     side=tk.LEFT, padx=2, pady=5)
    
    def create_canvas(self):
        """Create canvas for image display"""
        canvas_frame = tk.Frame(self.root, bg='#2c3e50')
        canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Canvas with scrollbars
        self.canvas = tk.Canvas(canvas_frame, bg='#34495e', highlightthickness=0)
        
        h_scroll = tk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL, command=self.canvas.xview)
        v_scroll = tk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        
        self.canvas.config(xscrollcommand=h_scroll.set, yscrollcommand=v_scroll.set)
        
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Placeholder text
        self.canvas.create_text(400, 300, text="Open an image to start editing",
                               fill='#95a5a6', font=('Arial', 16), tags='placeholder')
    
    def create_sidebar(self):
        """Create sidebar with editing controls"""
        sidebar = tk.Frame(self.root, bg='#34495e', width=250)
        sidebar.pack(side=tk.RIGHT, fill=tk.Y, padx=5, pady=5)
        sidebar.pack_propagate(False)
        
        tk.Label(sidebar, text="Image Adjustments", font=('Arial', 14, 'bold'),
                bg='#34495e', fg='white').pack(pady=10)
        
        # Brightness
        self.create_slider(sidebar, "Brightness", 0.5, 2.0, 1.0, self.adjust_brightness)
        
        # Contrast
        self.create_slider(sidebar, "Contrast", 0.5, 2.0, 1.0, self.adjust_contrast)
        
        # Saturation
        self.create_slider(sidebar, "Saturation", 0.0, 2.0, 1.0, self.adjust_saturation)
        
        # Sharpness
        self.create_slider(sidebar, "Sharpness", 0.0, 2.0, 1.0, self.adjust_sharpness)
        
        # Filters
        tk.Label(sidebar, text="Filters", font=('Arial', 12, 'bold'),
                bg='#34495e', fg='white').pack(pady=(20, 10))
        
        filter_frame = tk.Frame(sidebar, bg='#34495e')
        filter_frame.pack(fill=tk.X, padx=10)
        
        filters = [
            ("Blur", lambda: self.apply_filter('blur')),
            ("Sharpen", lambda: self.apply_filter('sharpen')),
            ("Edge Enhance", lambda: self.apply_filter('edge')),
            ("Emboss", lambda: self.apply_filter('emboss')),
            ("Grayscale", lambda: self.apply_filter('grayscale')),
            ("Sepia", lambda: self.apply_filter('sepia')),
        ]
        
        for i, (text, command) in enumerate(filters):
            tk.Button(filter_frame, text=text, command=command,
                     bg='#3498db', fg='white', font=('Arial', 8),
                     width=12).grid(row=i//2, column=i%2, padx=2, pady=2)
        
        # Resize
        tk.Label(sidebar, text="Resize", font=('Arial', 12, 'bold'),
                bg='#34495e', fg='white').pack(pady=(20, 10))
        
        resize_frame = tk.Frame(sidebar, bg='#34495e')
        resize_frame.pack(padx=10)
        
        tk.Label(resize_frame, text="Width:", bg='#34495e', fg='white').grid(row=0, column=0)
        self.width_entry = tk.Entry(resize_frame, width=8)
        self.width_entry.grid(row=0, column=1, padx=5)
        
        tk.Label(resize_frame, text="Height:", bg='#34495e', fg='white').grid(row=1, column=0)
        self.height_entry = tk.Entry(resize_frame, width=8)
        self.height_entry.grid(row=1, column=1, padx=5)
        
        tk.Button(sidebar, text="Apply Resize", command=self.resize_image,
                 bg='#27ae60', fg='white', width=20).pack(pady=5)
        
        # Crop
        tk.Button(sidebar, text="Crop Selection", command=self.crop_image,
                 bg='#f39c12', fg='white', width=20).pack(pady=5)
    
    def create_slider(self, parent, label, from_, to, default, command):
        """Create labeled slider"""
        frame = tk.Frame(parent, bg='#34495e')
        frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(frame, text=label, bg='#34495e', fg='white',
                font=('Arial', 9)).pack(anchor='w')
        
        var = tk.DoubleVar(value=default)
        
        slider = tk.Scale(frame, from_=from_, to=to, resolution=0.1,
                         orient=tk.HORIZONTAL, variable=var,
                         command=lambda v: command(float(v)),
                         bg='#34495e', fg='white', highlightthickness=0)
        slider.pack(fill=tk.X)
        
        return var
    
    def create_status_bar(self):
        """Create status bar"""
        self.status_bar = tk.Label(self.root, text="Ready", bg='#34495e',
                                  fg='white', anchor='w', padx=10, pady=5)
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
    
    def open_image(self):
        """Open image file"""
        filename = filedialog.askopenfilename(
            title="Open Image",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff"),
                ("All Files", "*.*")
            ]
        )
        
        if filename:
            try:
                self.original_image = Image.open(filename)
                self.current_image = self.original_image.copy()
                self.current_file = filename
                self.rotation = 0
                self.zoom_level = 1.0
                
                # Clear history
                self.history = [self.original_image.copy()]
                self.history_index = 0
                
                # Update dimension entries
                w, h = self.original_image.size
                self.width_entry.delete(0, tk.END)
                self.width_entry.insert(0, str(w))
                self.height_entry.delete(0, tk.END)
                self.height_entry.insert(0, str(h))
                
                self.display_current_image()
                self.status_bar.config(text=f"Loaded: {os.path.basename(filename)} ({w}x{h})")
                
            except Exception as e:
                messagebox.showerror("Error", f"Cannot open image:\n{str(e)}")
    
    def display_current_image(self):
        """Display current image on canvas"""
        if self.current_image is None:
            return
        
        # Remove placeholder
        self.canvas.delete('placeholder')
        
        # Calculate display size
        img = self.current_image.copy()
        w, h = img.size
        display_w = int(w * self.zoom_level)
        display_h = int(h * self.zoom_level)
        
        # Resize for display
        img = img.resize((display_w, display_h), Image.Resampling.LANCZOS)
        
        # Convert to PhotoImage
        self.photo = ImageTk.PhotoImage(img)
        
        # Update canvas
        self.canvas.delete('all')
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.photo)
        self.canvas.config(scrollregion=(0, 0, display_w, display_h))
    
    def save_to_history(self):
        """Save current state to history"""
        if self.current_image:
            # Remove future history
            self.history = self.history[:self.history_index + 1]
            # Add current state
            self.history.append(self.current_image.copy())
            self.history_index += 1
            # Limit history size
            if len(self.history) > 20:
                self.history.pop(0)
                self.history_index -= 1
    
    def undo(self):
        """Undo last operation"""
        if self.history_index > 0:
            self.history_index -= 1
            self.current_image = self.history[self.history_index].copy()
            self.display_current_image()
            self.status_bar.config(text="Undo successful")
    
    def rotate_image(self, angle):
        """Rotate image"""
        if self.current_image is None:
            return
        
        self.save_to_history()
        self.rotation = (self.rotation + angle) % 360
        self.current_image = self.current_image.rotate(-angle, expand=True)
        self.display_current_image()
        self.status_bar.config(text=f"Rotated {angle}°")
    
    def flip_image(self, direction):
        """Flip image"""
        if self.current_image is None:
            return
        
        self.save_to_history()
        
        if direction == 'horizontal':
            self.current_image = self.current_image.transpose(Image.FLIP_LEFT_RIGHT)
        else:
            self.current_image = self.current_image.transpose(Image.FLIP_TOP_BOTTOM)
        
        self.display_current_image()
        self.status_bar.config(text=f"Flipped {direction}")
    
    def adjust_brightness(self, value):
        """Adjust brightness"""
        if self.original_image is None:
            return
        
        enhancer = ImageEnhance.Brightness(self.original_image)
        self.current_image = enhancer.enhance(value)
        self.display_current_image()
    
    def adjust_contrast(self, value):
        """Adjust contrast"""
        if self.current_image is None:
            return
        
        enhancer = ImageEnhance.Contrast(self.current_image)
        result = enhancer.enhance(value)
        self.current_image = result
        self.display_current_image()
    
    def adjust_saturation(self, value):
        """Adjust color saturation"""
        if self.current_image is None:
            return
        
        enhancer = ImageEnhance.Color(self.current_image)
        result = enhancer.enhance(value)
        self.current_image = result
        self.display_current_image()
    
    def adjust_sharpness(self, value):
        """Adjust sharpness"""
        if self.current_image is None:
            return
        
        enhancer = ImageEnhance.Sharpness(self.current_image)
        result = enhancer.enhance(value)
        self.current_image = result
        self.display_current_image()
    
    def apply_filter(self, filter_type):
        """Apply image filter"""
        if self.current_image is None:
            return
        
        self.save_to_history()
        
        if filter_type == 'blur':
            self.current_image = self.current_image.filter(ImageFilter.BLUR)
        elif filter_type == 'sharpen':
            self.current_image = self.current_image.filter(ImageFilter.SHARPEN)
        elif filter_type == 'edge':
            self.current_image = self.current_image.filter(ImageFilter.EDGE_ENHANCE)
        elif filter_type == 'emboss':
            self.current_image = self.current_image.filter(ImageFilter.EMBOSS)
        elif filter_type == 'grayscale':
            self.current_image = self.current_image.convert('L').convert('RGB')
        elif filter_type == 'sepia':
            self.current_image = self.apply_sepia()
        
        self.display_current_image()
        self.status_bar.config(text=f"Applied {filter_type} filter")
    
    def apply_sepia(self):
        """Apply sepia tone"""
        img = self.current_image.copy()
        width, height = img.size
        pixels = img.load()
        
        for py in range(height):
            for px in range(width):
                r, g, b = img.getpixel((px, py))
                
                tr = int(0.393 * r + 0.769 * g + 0.189 * b)
                tg = int(0.349 * r + 0.686 * g + 0.168 * b)
                tb = int(0.272 * r + 0.534 * g + 0.131 * b)
                
                pixels[px, py] = (min(tr, 255), min(tg, 255), min(tb, 255))
        
        return img
    
    def resize_image(self):
        """Resize image to specified dimensions"""
        if self.current_image is None:
            return
        
        try:
            new_width = int(self.width_entry.get())
            new_height = int(self.height_entry.get())
            
            self.save_to_history()
            self.current_image = self.current_image.resize(
                (new_width, new_height), Image.Resampling.LANCZOS)
            self.display_current_image()
            self.status_bar.config(text=f"Resized to {new_width}x{new_height}")
            
        except ValueError:
            messagebox.showerror("Error", "Invalid dimensions")
    
    def crop_image(self):
        """Crop image (simplified - crops center)"""
        if self.current_image is None:
            return
        
        # Simple crop to 50% of image size centered
        w, h = self.current_image.size
        crop_w, crop_h = w // 2, h // 2
        left = (w - crop_w) // 2
        top = (h - crop_h) // 2
        
        self.save_to_history()
        self.current_image = self.current_image.crop(
            (left, top, left + crop_w, top + crop_h))
        self.display_current_image()
        self.status_bar.config(text="Image cropped")
    
    def zoom_in(self):
        """Zoom in"""
        self.zoom_level = min(self.zoom_level * 1.2, 5.0)
        self.display_current_image()
        self.status_bar.config(text=f"Zoom: {self.zoom_level:.1f}x")
    
    def zoom_out(self):
        """Zoom out"""
        self.zoom_level = max(self.zoom_level / 1.2, 0.1)
        self.display_current_image()
        self.status_bar.config(text=f"Zoom: {self.zoom_level:.1f}x")
    
    def fit_to_window(self):
        """Fit image to window"""
        if self.current_image is None:
            return
        
        canvas_w = self.canvas.winfo_width()
        canvas_h = self.canvas.winfo_height()
        img_w, img_h = self.current_image.size
        
        zoom_w = canvas_w / img_w
        zoom_h = canvas_h / img_h
        self.zoom_level = min(zoom_w, zoom_h) * 0.9
        
        self.display_current_image()
    
    def reset_image(self):
        """Reset to original image"""
        if self.original_image is None:
            return
        
        self.current_image = self.original_image.copy()
        self.history = [self.original_image.copy()]
        self.history_index = 0
        self.zoom_level = 1.0
        self.rotation = 0
        self.display_current_image()
        self.status_bar.config(text="Image reset to original")
    
    def save_image(self):
        """Save image"""
        if self.current_image is None:
            return
        
        if self.current_file:
            try:
                self.current_image.save(self.current_file)
                messagebox.showinfo("Success", "Image saved!")
                self.status_bar.config(text=f"Saved: {os.path.basename(self.current_file)}")
            except Exception as e:
                messagebox.showerror("Error", f"Cannot save:\n{str(e)}")
        else:
            self.save_as()
    
    def save_as(self):
        """Save image as new file"""
        if self.current_image is None:
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG", "*.png"),
                ("JPEG", "*.jpg"),
                ("All Files", "*.*")
            ]
        )
        
        if filename:
            try:
                self.current_image.save(filename)
                self.current_file = filename
                messagebox.showinfo("Success", "Image saved!")
                self.status_bar.config(text=f"Saved as: {os.path.basename(filename)}")
            except Exception as e:
                messagebox.showerror("Error", f"Cannot save:\n{str(e)}")

def main():
    root = tk.Tk()
    app = ImageEditor(root)
    root.mainloop()

if __name__ == "__main__":
    main()
