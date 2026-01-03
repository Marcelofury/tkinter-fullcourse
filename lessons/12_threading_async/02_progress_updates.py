"""
Lesson 12.2: Progress Updates
Real-time progress tracking using Queue and threading
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from queue import Queue

# =============================================================================
# EXAMPLE 1: Simple Progress Bar
# =============================================================================

class SimpleProgressApp:
    """Basic progress bar with threading"""
    
    def __init__(self, root):
        self.root = root
        root.title("Example 1: Simple Progress Bar")
        root.geometry("450x200")
        
        tk.Label(root, text="Simple Progress Tracking", 
                font=('Arial', 14, 'bold')).pack(pady=20)
        
        # Progress bar
        self.progress = ttk.Progressbar(root, length=350, mode='determinate')
        self.progress.pack(pady=20)
        
        # Status label
        self.status = tk.Label(root, text="Ready", font=('Arial', 10))
        self.status.pack()
        
        # Start button
        self.btn = tk.Button(root, text="Start Task", command=self.start_task,
                            bg='#27ae60', fg='white', font=('Arial', 12, 'bold'))
        self.btn.pack(pady=20)
    
    def start_task(self):
        """Start the background task"""
        self.btn.config(state=tk.DISABLED)
        self.progress['value'] = 0
        
        thread = threading.Thread(target=self.worker)
        thread.daemon = True
        thread.start()
    
    def worker(self):
        """Worker thread that updates progress"""
        for i in range(101):
            time.sleep(0.03)
            
            # Update progress bar (safe with after)
            self.root.after(0, lambda val=i: self.progress.config(value=val))
            self.root.after(0, lambda val=i: self.status.config(text=f"Progress: {val}%"))
        
        # Task complete
        self.root.after(0, lambda: self.status.config(text="Complete!", fg='green'))
        self.root.after(0, lambda: self.btn.config(state=tk.NORMAL))
        self.root.after(0, lambda: messagebox.showinfo("Done", "Task completed!"))


# =============================================================================
# EXAMPLE 2: Progress with Queue
# =============================================================================

class QueueProgressApp:
    """Progress updates using Queue for communication"""
    
    def __init__(self, root):
        self.root = root
        root.title("Example 2: Progress with Queue")
        root.geometry("500x300")
        
        self.queue = Queue()
        
        tk.Label(root, text="Progress Updates via Queue", 
                font=('Arial', 14, 'bold')).pack(pady=20)
        
        # Progress bar
        self.progress = ttk.Progressbar(root, length=400, mode='determinate')
        self.progress.pack(pady=10)
        
        # Status messages
        self.status = tk.Label(root, text="Ready", font=('Arial', 10), fg='blue')
        self.status.pack(pady=5)
        
        # Detail label
        self.detail = tk.Label(root, text="", font=('Arial', 9), fg='grey')
        self.detail.pack()
        
        # Start button
        tk.Button(root, text="Process 20 Items", command=self.start_processing,
                 bg='#3498db', fg='white', font=('Arial', 12, 'bold')).pack(pady=20)
        
        # Start queue checking
        self.check_queue()
    
    def start_processing(self):
        """Start processing items"""
        self.progress['value'] = 0
        
        thread = threading.Thread(target=self.process_items)
        thread.daemon = True
        thread.start()
    
    def process_items(self):
        """Worker thread - processes 20 items"""
        total_items = 20
        
        for i in range(1, total_items + 1):
            # Simulate processing
            time.sleep(0.2)
            
            # Send progress update to queue
            progress = (i / total_items) * 100
            self.queue.put({
                'type': 'progress',
                'value': progress,
                'message': f"Processing item {i} of {total_items}...",
                'detail': f"Item_{i:03d}.txt"
            })
        
        # Send completion message
        self.queue.put({
            'type': 'complete',
            'message': f"All {total_items} items processed!"
        })
    
    def check_queue(self):
        """Check queue for updates from worker thread"""
        try:
            while True:
                msg = self.queue.get_nowait()
                
                if msg['type'] == 'progress':
                    self.progress['value'] = msg['value']
                    self.status.config(text=msg['message'], fg='orange')
                    self.detail.config(text=msg['detail'])
                
                elif msg['type'] == 'complete':
                    self.status.config(text=msg['message'], fg='green')
                    self.detail.config(text='')
                    messagebox.showinfo("Complete", msg['message'])
        
        except:
            pass
        
        # Check again in 100ms
        self.root.after(100, self.check_queue)


# =============================================================================
# EXAMPLE 3: Multi-Step Process
# =============================================================================

class MultiStepProgressApp:
    """Progress through multiple steps"""
    
    def __init__(self, root):
        self.root = root
        root.title("Example 3: Multi-Step Process")
        root.geometry("550x350")
        
        self.queue = Queue()
        
        tk.Label(root, text="Multi-Step Installation Process", 
                font=('Arial', 14, 'bold')).pack(pady=20)
        
        # Overall progress
        tk.Label(root, text="Overall Progress:", font=('Arial', 10)).pack(anchor='w', padx=40)
        self.overall_progress = ttk.Progressbar(root, length=450, mode='determinate')
        self.overall_progress.pack(pady=5, padx=40)
        
        # Current step
        tk.Label(root, text="Current Step:", font=('Arial', 10)).pack(anchor='w', padx=40, pady=(15, 0))
        self.step_label = tk.Label(root, text="Not started", font=('Arial', 10), fg='grey')
        self.step_label.pack(anchor='w', padx=40)
        
        self.step_progress = ttk.Progressbar(root, length=450, mode='determinate')
        self.step_progress.pack(pady=5, padx=40)
        
        # Log area
        tk.Label(root, text="Log:", font=('Arial', 10)).pack(anchor='w', padx=40, pady=(15, 0))
        
        log_frame = tk.Frame(root)
        log_frame.pack(padx=40, pady=5, fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(log_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.log = tk.Text(log_frame, height=5, width=60, yscrollcommand=scrollbar.set, 
                          font=('Courier', 9))
        self.log.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.log.yview)
        
        # Start button
        tk.Button(root, text="Start Installation", command=self.start_installation,
                 bg='#27ae60', fg='white', font=('Arial', 12, 'bold')).pack(pady=10)
        
        self.check_queue()
    
    def start_installation(self):
        """Start the installation process"""
        self.log.delete(1.0, tk.END)
        self.overall_progress['value'] = 0
        self.step_progress['value'] = 0
        
        thread = threading.Thread(target=self.install_worker)
        thread.daemon = True
        thread.start()
    
    def install_worker(self):
        """Worker thread - simulates multi-step installation"""
        steps = [
            ("Downloading files", 5),
            ("Extracting archive", 3),
            ("Installing dependencies", 7),
            ("Configuring settings", 4),
            ("Finalizing installation", 2)
        ]
        
        total_steps = len(steps)
        
        for step_num, (step_name, substeps) in enumerate(steps, 1):
            # Update current step
            self.queue.put({
                'type': 'step',
                'name': f"Step {step_num}/{total_steps}: {step_name}"
            })
            
            # Process substeps
            for substep in range(1, substeps + 1):
                time.sleep(0.3)
                
                # Update step progress
                step_progress = (substep / substeps) * 100
                self.queue.put({
                    'type': 'step_progress',
                    'value': step_progress
                })
                
                # Update overall progress
                overall_progress = ((step_num - 1) / total_steps + substep / (substeps * total_steps)) * 100
                self.queue.put({
                    'type': 'overall_progress',
                    'value': overall_progress
                })
                
                # Log message
                self.queue.put({
                    'type': 'log',
                    'message': f"[{step_name}] Substep {substep}/{substeps} complete"
                })
        
        # Complete
        self.queue.put({'type': 'complete'})
    
    def check_queue(self):
        """Process queue messages"""
        try:
            while True:
                msg = self.queue.get_nowait()
                
                if msg['type'] == 'step':
                    self.step_label.config(text=msg['name'], fg='blue')
                    self.step_progress['value'] = 0
                
                elif msg['type'] == 'step_progress':
                    self.step_progress['value'] = msg['value']
                
                elif msg['type'] == 'overall_progress':
                    self.overall_progress['value'] = msg['value']
                
                elif msg['type'] == 'log':
                    self.log.insert(tk.END, msg['message'] + '\n')
                    self.log.see(tk.END)
                
                elif msg['type'] == 'complete':
                    self.step_label.config(text="Installation Complete!", fg='green')
                    messagebox.showinfo("Success", "Installation completed successfully!")
        
        except:
            pass
        
        self.root.after(50, self.check_queue)


# =============================================================================
# MAIN MENU
# =============================================================================

def main():
    """Main menu"""
    root = tk.Tk()
    root.title("Lesson 12.2: Progress Updates")
    root.geometry("500x400")
    root.config(bg='white')
    
    tk.Label(root, text="Progress Update Examples", font=('Arial', 20, 'bold'), 
             bg='white').pack(pady=30)
    
    def open_example(example_class):
        window = tk.Toplevel(root)
        example_class(window)
    
    examples = [
        ("Simple Progress Bar", SimpleProgressApp, 
         "Basic progress bar with percentage"),
        ("Progress with Queue", QueueProgressApp, 
         "Using Queue for thread communication"),
        ("Multi-Step Process", MultiStepProgressApp, 
         "Complex process with multiple steps")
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
