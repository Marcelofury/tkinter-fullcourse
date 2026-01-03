"""
Lesson 12 Exercise: Build a Batch Image Processor
Process multiple images with threading and progress tracking
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import time
import os
from queue import Queue
from PIL import Image, ImageFilter

# =============================================================================
# TASK: Build a complete image batch processor with threading
# =============================================================================

class ImageProcessorApp:
    """Batch image processor with progress tracking"""
    
    def __init__(self, root):
        self.root = root
        root.title("Exercise: Batch Image Processor")
        root.geometry("700x600")
        
        self.queue = Queue()
        self.image_files = []
        self.is_processing = False
        
        # TODO 1: Create title label
        
        # TODO 2: Create file selection area with listbox and buttons
        
        # TODO 3: Create processing options (resize, filters, etc.)
        
        # TODO 4: Create progress indicators
        
        # TODO 5: Create start/cancel buttons
        
        # TODO 6: Start queue checking
        self._create_ui()
        self.check_queue()
    
    def _create_ui(self):
        """Create the user interface"""
        # Title
        tk.Label(self.root, text="Batch Image Processor", 
                font=('Arial', 16, 'bold')).pack(pady=15)
        
        # File list section
        list_frame = tk.LabelFrame(self.root, text="Images to Process", 
                                   font=('Arial', 11, 'bold'), padx=10, pady=10)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Listbox with scrollbar
        list_container = tk.Frame(list_frame)
        list_container.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(list_container)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.file_listbox = tk.Listbox(list_container, yscrollcommand=scrollbar.set,
                                       font=('Courier', 9), height=10)
        self.file_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.file_listbox.yview)
        
        # File buttons
        file_btn_frame = tk.Frame(list_frame)
        file_btn_frame.pack(pady=5)
        
        tk.Button(file_btn_frame, text="Add Images", command=self.add_images,
                 bg='#3498db', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        
        tk.Button(file_btn_frame, text="Clear List", command=self.clear_list,
                 bg='#95a5a6', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        
        # Processing options
        options_frame = tk.LabelFrame(self.root, text="Processing Options", 
                                     font=('Arial', 11, 'bold'), padx=10, pady=10)
        options_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Resize option
        resize_frame = tk.Frame(options_frame)
        resize_frame.pack(fill=tk.X, pady=5)
        
        self.resize_var = tk.BooleanVar(value=True)
        tk.Checkbutton(resize_frame, text="Resize to:", variable=self.resize_var,
                      font=('Arial', 10)).pack(side=tk.LEFT)
        
        self.width_var = tk.IntVar(value=800)
        tk.Spinbox(resize_frame, from_=100, to=2000, increment=100,
                  textvariable=self.width_var, width=8).pack(side=tk.LEFT, padx=5)
        
        tk.Label(resize_frame, text="x").pack(side=tk.LEFT)
        
        self.height_var = tk.IntVar(value=600)
        tk.Spinbox(resize_frame, from_=100, to=2000, increment=100,
                  textvariable=self.height_var, width=8).pack(side=tk.LEFT, padx=5)
        
        # Filter option
        filter_frame = tk.Frame(options_frame)
        filter_frame.pack(fill=tk.X, pady=5)
        
        self.filter_var = tk.BooleanVar(value=False)
        tk.Checkbutton(filter_frame, text="Apply filter:", variable=self.filter_var,
                      font=('Arial', 10)).pack(side=tk.LEFT)
        
        self.filter_type = tk.StringVar(value="BLUR")
        tk.OptionMenu(filter_frame, self.filter_type, "BLUR", "SHARPEN", 
                     "CONTOUR", "GRAYSCALE").pack(side=tk.LEFT, padx=5)
        
        # Progress section
        progress_frame = tk.LabelFrame(self.root, text="Progress", 
                                      font=('Arial', 11, 'bold'), padx=10, pady=10)
        progress_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Overall progress
        tk.Label(progress_frame, text="Overall:", font=('Arial', 10)).pack(anchor='w')
        self.overall_progress = ttk.Progressbar(progress_frame, length=640, 
                                               mode='determinate')
        self.overall_progress.pack(pady=5)
        
        # Status
        self.status_label = tk.Label(progress_frame, text="Ready", 
                                     font=('Arial', 10), fg='blue')
        self.status_label.pack()
        
        # Current file
        self.current_file_label = tk.Label(progress_frame, text="", 
                                          font=('Arial', 9), fg='grey')
        self.current_file_label.pack()
        
        # Control buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=15)
        
        self.start_btn = tk.Button(btn_frame, text="▶ Start Processing", 
                                   command=self.start_processing,
                                   bg='#27ae60', fg='white', 
                                   font=('Arial', 12, 'bold'), width=18)
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        self.cancel_btn = tk.Button(btn_frame, text="✕ Cancel", 
                                    command=self.cancel_processing,
                                    bg='#e74c3c', fg='white', 
                                    font=('Arial', 12, 'bold'), width=18,
                                    state=tk.DISABLED)
        self.cancel_btn.pack(side=tk.LEFT, padx=5)
    
    def add_images(self):
        """Add images to the list"""
        files = filedialog.askopenfilenames(
            title="Select images",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.gif"),
                ("All files", "*.*")
            ]
        )
        
        for file in files:
            if file not in self.image_files:
                self.image_files.append(file)
                self.file_listbox.insert(tk.END, f"⬜ {os.path.basename(file)}")
    
    def clear_list(self):
        """Clear the file list"""
        self.image_files = []
        self.file_listbox.delete(0, tk.END)
    
    def start_processing(self):
        """Start processing images"""
        if not self.image_files:
            messagebox.showwarning("No Files", "Please add some images first!")
            return
        
        # Ask for output directory
        output_dir = filedialog.askdirectory(title="Select output directory")
        if not output_dir:
            return
        
        self.is_processing = True
        self.start_btn.config(state=tk.DISABLED)
        self.cancel_btn.config(state=tk.NORMAL)
        self.overall_progress['value'] = 0
        
        # TODO: Start processing thread
        thread = threading.Thread(target=self.process_worker, args=(output_dir,))
        thread.daemon = True
        thread.start()
    
    def cancel_processing(self):
        """Cancel the processing"""
        self.is_processing = False
        self.status_label.config(text="Cancelled by user", fg='red')
    
    def process_worker(self, output_dir):
        """Worker thread to process images"""
        total = len(self.image_files)
        
        for i, filepath in enumerate(self.image_files):
            if not self.is_processing:
                break
            
            try:
                filename = os.path.basename(filepath)
                
                # Update status
                self.queue.put({
                    'type': 'status',
                    'message': f"Processing {i+1}/{total}...",
                    'current': f"Current: {filename}"
                })
                
                # TODO: Process the image
                # 1. Open image
                img = Image.open(filepath)
                
                # 2. Resize if enabled
                if self.resize_var.get():
                    size = (self.width_var.get(), self.height_var.get())
                    img = img.resize(size, Image.Resampling.LANCZOS)
                
                # 3. Apply filter if enabled
                if self.filter_var.get():
                    filter_type = self.filter_type.get()
                    if filter_type == "BLUR":
                        img = img.filter(ImageFilter.BLUR)
                    elif filter_type == "SHARPEN":
                        img = img.filter(ImageFilter.SHARPEN)
                    elif filter_type == "CONTOUR":
                        img = img.filter(ImageFilter.CONTOUR)
                    elif filter_type == "GRAYSCALE":
                        img = img.convert('L')
                
                # 4. Save processed image
                output_path = os.path.join(output_dir, f"processed_{filename}")
                img.save(output_path)
                
                # Simulate some processing time
                time.sleep(0.5)
                
                # Update progress
                self.queue.put({
                    'type': 'progress',
                    'value': ((i + 1) / total) * 100,
                    'index': i
                })
            
            except Exception as e:
                self.queue.put({
                    'type': 'error',
                    'message': f"Error processing {filename}: {str(e)}"
                })
        
        # Complete
        if self.is_processing:
            self.queue.put({'type': 'complete'})
        
        self.is_processing = False
    
    def check_queue(self):
        """Check queue for updates from worker thread"""
        try:
            while True:
                msg = self.queue.get_nowait()
                
                if msg['type'] == 'status':
                    self.status_label.config(text=msg['message'], fg='orange')
                    self.current_file_label.config(text=msg['current'])
                
                elif msg['type'] == 'progress':
                    self.overall_progress['value'] = msg['value']
                    # Update listbox item
                    text = self.file_listbox.get(msg['index'])
                    self.file_listbox.delete(msg['index'])
                    self.file_listbox.insert(msg['index'], text.replace('⬜', '✅'))
                
                elif msg['type'] == 'complete':
                    self.status_label.config(text="Processing complete!", fg='green')
                    self.current_file_label.config(text='')
                    self.start_btn.config(state=tk.NORMAL)
                    self.cancel_btn.config(state=tk.DISABLED)
                    messagebox.showinfo("Complete", 
                                       f"Processed {len(self.image_files)} images successfully!")
                
                elif msg['type'] == 'error':
                    messagebox.showerror("Error", msg['message'])
        
        except:
            pass
        
        # Check again in 100ms
        self.root.after(100, self.check_queue)


# =============================================================================
# HINTS AND TIPS
# =============================================================================

def show_hints():
    """Show hints window"""
    hint_window = tk.Tk()
    hint_window.title("Exercise Hints")
    hint_window.geometry("600x500")
    
    tk.Label(hint_window, text="💡 Exercise Hints", 
            font=('Arial', 16, 'bold')).pack(pady=20)
    
    hints_text = """
Key Concepts to Implement:

1. Threading Basics:
   • Create a worker thread that processes images
   • Use daemon=True so thread exits when app closes
   • Never update GUI directly from worker thread

2. Thread-Safe Communication:
   • Use Queue() to send messages from worker to main thread
   • Check queue periodically with after()
   • Message types: 'status', 'progress', 'complete', 'error'

3. Progress Tracking:
   • Calculate progress as (current / total) * 100
   • Update progress bar via queue messages
   • Update listbox items to show completion (⬜ → ✅)

4. Image Processing:
   • Use PIL/Pillow to open images
   • img.resize() for resizing
   • img.filter() for filters
   • img.save() to save processed images

5. Cancellation:
   • Use a flag (is_processing) to allow cancellation
   • Check flag in worker loop
   • Break loop if flag is False

6. Error Handling:
   • Wrap image processing in try/except
   • Send error messages via queue
   • Continue processing remaining images

Example Queue Message:
    self.queue.put({
        'type': 'progress',
        'value': 50,
        'message': 'Processing image 5 of 10'
    })

The solution is already implemented above - try to understand
each part and how threading makes the GUI responsive!
"""
    
    text = tk.Text(hint_window, wrap=tk.WORD, font=('Courier', 10), padx=20, pady=20)
    text.pack(fill=tk.BOTH, expand=True)
    text.insert(1.0, hints_text)
    text.config(state=tk.DISABLED)
    
    tk.Button(hint_window, text="Close", command=hint_window.destroy,
             bg='#3498db', fg='white', font=('Arial', 11, 'bold')).pack(pady=10)
    
    hint_window.mainloop()


# =============================================================================
# MAIN
# =============================================================================

def main():
    """Main application"""
    root = tk.Tk()
    app = ImageProcessorApp(root)
    
    # Add menu
    menubar = tk.Menu(root)
    root.config(menu=menubar)
    
    help_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="Help", menu=help_menu)
    help_menu.add_command(label="Show Hints", command=show_hints)
    
    root.mainloop()


if __name__ == "__main__":
    # Check if PIL is installed
    try:
        import PIL
        main()
    except ImportError:
        print("This exercise requires PIL/Pillow.")
        print("Install it with: pip install Pillow")
        
        # Still show the app but with a warning
        root = tk.Tk()
        root.title("Warning")
        root.geometry("400x200")
        
        tk.Label(root, text="⚠️ PIL/Pillow Not Installed", 
                font=('Arial', 14, 'bold'), fg='red').pack(pady=20)
        
        tk.Label(root, text="This exercise requires the Pillow library.", 
                font=('Arial', 10)).pack()
        
        tk.Label(root, text="Install it with:", font=('Arial', 10, 'bold')).pack(pady=10)
        
        tk.Label(root, text="pip install Pillow", font=('Courier', 11), 
                bg='#f0f0f0', relief=tk.SUNKEN, padx=10, pady=5).pack()
        
        tk.Button(root, text="Close", command=root.destroy,
                 bg='#3498db', fg='white', font=('Arial', 11, 'bold')).pack(pady=20)
        
        root.mainloop()
