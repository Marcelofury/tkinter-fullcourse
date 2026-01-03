"""
Lesson 12.3: File Operations with Threading
Async file handling - reading, writing, downloading
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import time
import os
from queue import Queue

# =============================================================================
# EXAMPLE 1: Large File Reader
# =============================================================================

class FileReaderApp:
    """Read large files without freezing GUI"""
    
    def __init__(self, root):
        self.root = root
        root.title("Example 1: Large File Reader")
        root.geometry("600x500")
        
        tk.Label(root, text="Async File Reader", 
                font=('Arial', 14, 'bold')).pack(pady=15)
        
        # File selection
        file_frame = tk.Frame(root)
        file_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.file_label = tk.Label(file_frame, text="No file selected", 
                                    anchor='w', bg='#ecf0f1', relief=tk.SUNKEN, padx=10)
        self.file_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        tk.Button(file_frame, text="Browse", command=self.browse_file,
                 bg='#95a5a6', fg='white').pack(side=tk.LEFT, padx=(5, 0))
        
        # Progress
        self.progress = ttk.Progressbar(root, length=550, mode='indeterminate')
        self.progress.pack(pady=10, padx=20)
        
        # Status
        self.status = tk.Label(root, text="Ready", fg='blue', font=('Arial', 10))
        self.status.pack()
        
        # Read button
        self.read_btn = tk.Button(root, text="Read File", command=self.read_file,
                                  bg='#3498db', fg='white', font=('Arial', 12, 'bold'),
                                  state=tk.DISABLED)
        self.read_btn.pack(pady=15)
        
        # Text display
        text_frame = tk.Frame(root)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text_display = tk.Text(text_frame, yscrollcommand=scrollbar.set,
                                    font=('Courier', 9), wrap=tk.WORD)
        self.text_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text_display.yview)
        
        self.file_path = None
    
    def browse_file(self):
        """Browse for a file"""
        filename = filedialog.askopenfilename(
            title="Select a text file",
            filetypes=[("Text files", "*.txt"), ("Python files", "*.py"), 
                      ("All files", "*.*")]
        )
        
        if filename:
            self.file_path = filename
            self.file_label.config(text=os.path.basename(filename))
            self.read_btn.config(state=tk.NORMAL)
    
    def read_file(self):
        """Read file in background thread"""
        if not self.file_path:
            return
        
        self.text_display.delete(1.0, tk.END)
        self.read_btn.config(state=tk.DISABLED)
        self.progress.start(10)
        self.status.config(text="Reading file...", fg='orange')
        
        thread = threading.Thread(target=self.read_worker)
        thread.daemon = True
        thread.start()
    
    def read_worker(self):
        """Worker thread to read file"""
        try:
            with open(self.file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # Update GUI
            self.root.after(0, lambda: self.text_display.insert(1.0, content))
            self.root.after(0, lambda: self.status.config(
                text=f"File loaded ({len(content)} characters)", fg='green'))
        
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", str(e)))
            self.root.after(0, lambda: self.status.config(text="Error reading file", fg='red'))
        
        finally:
            self.root.after(0, self.progress.stop)
            self.root.after(0, lambda: self.read_btn.config(state=tk.NORMAL))


# =============================================================================
# EXAMPLE 2: File Writer with Progress
# =============================================================================

class FileWriterApp:
    """Write large amounts of data with progress"""
    
    def __init__(self, root):
        self.root = root
        root.title("Example 2: File Writer")
        root.geometry("500x350")
        
        self.queue = Queue()
        
        tk.Label(root, text="Generate Large File", 
                font=('Arial', 14, 'bold')).pack(pady=20)
        
        # Options
        option_frame = tk.Frame(root)
        option_frame.pack(pady=10)
        
        tk.Label(option_frame, text="Number of lines:").pack(side=tk.LEFT)
        self.lines_var = tk.IntVar(value=10000)
        tk.Spinbox(option_frame, from_=1000, to=100000, increment=1000,
                  textvariable=self.lines_var, width=10).pack(side=tk.LEFT, padx=10)
        
        # Progress
        self.progress = ttk.Progressbar(root, length=400, mode='determinate')
        self.progress.pack(pady=20)
        
        self.status = tk.Label(root, text="Ready", font=('Arial', 10))
        self.status.pack()
        
        # Generate button
        self.gen_btn = tk.Button(root, text="Generate & Save File", 
                                command=self.generate_file,
                                bg='#27ae60', fg='white', font=('Arial', 12, 'bold'))
        self.gen_btn.pack(pady=20)
        
        tk.Label(root, text="This will create a large text file without freezing the GUI",
                font=('Arial', 9, 'italic'), fg='grey').pack()
        
        self.check_queue()
    
    def generate_file(self):
        """Start file generation"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if not filename:
            return
        
        self.gen_btn.config(state=tk.DISABLED)
        self.progress['value'] = 0
        
        thread = threading.Thread(target=self.write_worker, args=(filename,))
        thread.daemon = True
        thread.start()
    
    def write_worker(self, filename):
        """Worker thread to write file"""
        try:
            total_lines = self.lines_var.get()
            
            with open(filename, 'w') as f:
                for i in range(1, total_lines + 1):
                    f.write(f"Line {i}: This is some sample data for testing.\n")
                    
                    # Update progress every 100 lines
                    if i % 100 == 0:
                        progress = (i / total_lines) * 100
                        self.queue.put({
                            'type': 'progress',
                            'value': progress,
                            'message': f"Writing line {i:,} of {total_lines:,}..."
                        })
            
            # Success
            self.queue.put({
                'type': 'complete',
                'message': f"File saved: {os.path.basename(filename)}"
            })
        
        except Exception as e:
            self.queue.put({
                'type': 'error',
                'message': str(e)
            })
    
    def check_queue(self):
        """Check queue for updates"""
        try:
            while True:
                msg = self.queue.get_nowait()
                
                if msg['type'] == 'progress':
                    self.progress['value'] = msg['value']
                    self.status.config(text=msg['message'], fg='orange')
                
                elif msg['type'] == 'complete':
                    self.progress['value'] = 100
                    self.status.config(text=msg['message'], fg='green')
                    self.gen_btn.config(state=tk.NORMAL)
                    messagebox.showinfo("Success", "File generated successfully!")
                
                elif msg['type'] == 'error':
                    self.status.config(text="Error occurred", fg='red')
                    self.gen_btn.config(state=tk.NORMAL)
                    messagebox.showerror("Error", msg['message'])
        
        except:
            pass
        
        self.root.after(50, self.check_queue)


# =============================================================================
# EXAMPLE 3: Simulated File Downloader
# =============================================================================

class FileDownloaderApp:
    """Simulate downloading files with progress"""
    
    def __init__(self, root):
        self.root = root
        root.title("Example 3: File Downloader")
        root.geometry("550x400")
        
        self.queue = Queue()
        self.downloads = []
        
        tk.Label(root, text="Multi-File Downloader", 
                font=('Arial', 14, 'bold')).pack(pady=20)
        
        # File list
        list_frame = tk.Frame(root)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.file_list = tk.Listbox(list_frame, yscrollcommand=scrollbar.set,
                                    font=('Courier', 9))
        self.file_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.file_list.yview)
        
        # Add some sample files
        files = [
            "document.pdf (2.3 MB)",
            "image.jpg (1.8 MB)",
            "video.mp4 (15.2 MB)",
            "archive.zip (8.7 MB)",
            "music.mp3 (4.1 MB)"
        ]
        
        for file in files:
            self.file_list.insert(tk.END, f"⬜ {file}")
        
        # Progress
        self.progress = ttk.Progressbar(root, length=500, mode='determinate')
        self.progress.pack(pady=10, padx=20)
        
        self.status = tk.Label(root, text="Ready to download", 
                              font=('Arial', 10), fg='blue')
        self.status.pack()
        
        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=15)
        
        self.download_btn = tk.Button(btn_frame, text="Download All", 
                                      command=self.download_all,
                                      bg='#3498db', fg='white', 
                                      font=('Arial', 11, 'bold'), width=15)
        self.download_btn.pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Reset", command=self.reset,
                 bg='#95a5a6', fg='white', font=('Arial', 11, 'bold'), 
                 width=15).pack(side=tk.LEFT, padx=5)
        
        self.check_queue()
    
    def download_all(self):
        """Start downloading all files"""
        self.download_btn.config(state=tk.DISABLED)
        self.progress['value'] = 0
        
        thread = threading.Thread(target=self.download_worker)
        thread.daemon = True
        thread.start()
    
    def download_worker(self):
        """Worker thread to simulate downloads"""
        total_files = self.file_list.size()
        
        for i in range(total_files):
            # Simulate download (random time between 1-3 seconds)
            filename = self.file_list.get(i).split(' ', 1)[1]
            
            self.queue.put({
                'type': 'start',
                'index': i,
                'filename': filename
            })
            
            # Simulate downloading
            time.sleep(2)  # Simulate download time
            
            self.queue.put({
                'type': 'complete',
                'index': i,
                'filename': filename
            })
            
            # Update overall progress
            progress = ((i + 1) / total_files) * 100
            self.queue.put({
                'type': 'progress',
                'value': progress
            })
        
        # All complete
        self.queue.put({'type': 'all_complete'})
    
    def reset(self):
        """Reset the list"""
        for i in range(self.file_list.size()):
            text = self.file_list.get(i)
            if text.startswith('✅'):
                self.file_list.delete(i)
                self.file_list.insert(i, text.replace('✅', '⬜'))
        
        self.progress['value'] = 0
        self.status.config(text="Ready to download", fg='blue')
        self.download_btn.config(state=tk.NORMAL)
    
    def check_queue(self):
        """Process queue messages"""
        try:
            while True:
                msg = self.queue.get_nowait()
                
                if msg['type'] == 'start':
                    self.status.config(text=f"Downloading {msg['filename']}...", fg='orange')
                
                elif msg['type'] == 'complete':
                    # Update list item
                    text = self.file_list.get(msg['index'])
                    self.file_list.delete(msg['index'])
                    self.file_list.insert(msg['index'], text.replace('⬜', '✅'))
                
                elif msg['type'] == 'progress':
                    self.progress['value'] = msg['value']
                
                elif msg['type'] == 'all_complete':
                    self.status.config(text="All downloads complete!", fg='green')
                    self.download_btn.config(state=tk.NORMAL)
                    messagebox.showinfo("Complete", "All files downloaded successfully!")
        
        except:
            pass
        
        self.root.after(100, self.check_queue)


# =============================================================================
# MAIN MENU
# =============================================================================

def main():
    """Main menu"""
    root = tk.Tk()
    root.title("Lesson 12.3: File Operations")
    root.geometry("500x400")
    root.config(bg='white')
    
    tk.Label(root, text="File Operations with Threading", 
             font=('Arial', 20, 'bold'), bg='white').pack(pady=30)
    
    def open_example(example_class):
        window = tk.Toplevel(root)
        example_class(window)
    
    examples = [
        ("Large File Reader", FileReaderApp, 
         "Read files without freezing the GUI"),
        ("File Writer with Progress", FileWriterApp, 
         "Generate large files with progress tracking"),
        ("File Downloader", FileDownloaderApp, 
         "Download multiple files concurrently")
    ]
    
    for title, example_class, description in examples:
        frame = tk.Frame(root, bg='white')
        frame.pack(fill=tk.X, padx=40, pady=10)
        
        btn = tk.Button(frame, text=title, 
                       command=lambda cls=example_class: open_example(cls),
                       bg='#3498db', fg='white', font=('Arial', 11, 'bold'),
                       cursor='hand2', width=30, anchor='w', pady=8)
        btn.pack(fill=tk.X)
        
        tk.Label(frame, text=description, bg='white', fg='grey', 
                font=('Arial', 9, 'italic')).pack(anchor='w', padx=10)
    
    root.mainloop()


if __name__ == "__main__":
    main()
