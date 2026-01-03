# Lesson 12: Threading and Async Operations

## 🎯 Learning Objectives
- Understand why GUIs freeze during long operations
- Use threading to keep the GUI responsive
- Safely update GUI from background threads
- Create progress dialogs for long tasks
- Handle async file operations and network requests

---

## ⚠️ The GUI Freeze Problem

### What Happens Without Threading?

When you run a long operation in a Tkinter event handler, the **entire GUI freezes** because:

1. Tkinter runs in a **single thread** (the main thread)
2. Long operations **block** the event loop
3. The GUI can't process events (clicks, redraws) until the operation finishes

**Example of a frozen GUI**:
```python
def slow_operation():
    # This freezes the entire GUI for 5 seconds!
    time.sleep(5)
    messagebox.showinfo("Done", "Operation complete")

button = tk.Button(root, text="Run", command=slow_operation)
```

**Problem**: You can't click other buttons, close the window, or see any updates!

---

## 🧵 Solution: Threading

Run long operations in a **separate thread** so the main thread can keep processing GUI events.

### Basic Threading Pattern

```python
import threading
import time

def long_operation():
    """This runs in a background thread"""
    time.sleep(5)  # Simulate work
    print("Done!")

def start_operation():
    """Start the operation in a thread"""
    thread = threading.Thread(target=long_operation)
    thread.daemon = True  # Thread dies when main program exits
    thread.start()
```

---

## ⚡ Thread-Safe GUI Updates

### ❌ WRONG: Direct GUI Update from Thread

```python
def worker_thread():
    time.sleep(2)
    label.config(text="Done!")  # DANGEROUS! Can crash!
```

**Problem**: Tkinter is **not thread-safe**. Only the main thread should update widgets.

### ✅ CORRECT: Use `after()` or Queue

**Method 1: Using `after()`**

```python
def worker_thread():
    time.sleep(2)
    # Schedule GUI update in main thread
    root.after(0, lambda: label.config(text="Done!"))
```

**Method 2: Using Queue**

```python
from queue import Queue

result_queue = Queue()

def worker_thread():
    time.sleep(2)
    result_queue.put("Done!")

def check_queue():
    try:
        result = result_queue.get_nowait()
        label.config(text=result)
    except:
        pass
    root.after(100, check_queue)  # Check again in 100ms

# Start checking
check_queue()
```

---

## 📊 Common Threading Patterns

### Pattern 1: Simple Background Task

```python
import threading

class App:
    def __init__(self, root):
        self.root = root
        self.button = tk.Button(root, text="Start", command=self.start_task)
        self.button.pack()
        self.label = tk.Label(root, text="Ready")
        self.label.pack()
    
    def start_task(self):
        self.button.config(state=tk.DISABLED)
        self.label.config(text="Working...")
        
        thread = threading.Thread(target=self.background_work)
        thread.daemon = True
        thread.start()
    
    def background_work(self):
        time.sleep(3)  # Simulate work
        # Update GUI from main thread
        self.root.after(0, self.task_complete)
    
    def task_complete(self):
        self.label.config(text="Complete!")
        self.button.config(state=tk.NORMAL)
```

### Pattern 2: Progress Updates

```python
from queue import Queue

class ProgressApp:
    def __init__(self, root):
        self.root = root
        self.progress_queue = Queue()
        
        self.progress_label = tk.Label(root, text="0%")
        self.progress_label.pack()
        
        self.button = tk.Button(root, text="Start", command=self.start)
        self.button.pack()
        
        # Start queue checking
        self.check_queue()
    
    def start(self):
        thread = threading.Thread(target=self.worker)
        thread.daemon = True
        thread.start()
    
    def worker(self):
        for i in range(101):
            time.sleep(0.05)
            self.progress_queue.put(i)
    
    def check_queue(self):
        try:
            progress = self.progress_queue.get_nowait()
            self.progress_label.config(text=f"{progress}%")
        except:
            pass
        self.root.after(50, self.check_queue)
```

### Pattern 3: Cancellable Task

```python
class CancellableTask:
    def __init__(self, root):
        self.root = root
        self.stop_event = threading.Event()
        
        self.label = tk.Label(root, text="Idle")
        self.label.pack()
        
        tk.Button(root, text="Start", command=self.start).pack()
        tk.Button(root, text="Cancel", command=self.cancel).pack()
    
    def start(self):
        self.stop_event.clear()
        thread = threading.Thread(target=self.worker)
        thread.daemon = True
        thread.start()
    
    def worker(self):
        for i in range(100):
            if self.stop_event.is_set():
                self.root.after(0, lambda: self.label.config(text="Cancelled"))
                return
            
            time.sleep(0.1)
            self.root.after(0, lambda n=i: self.label.config(text=f"Step {n}"))
        
        self.root.after(0, lambda: self.label.config(text="Complete"))
    
    def cancel(self):
        self.stop_event.set()
```

---

## 🎨 Progress Dialog

Create a modal dialog to show progress:

```python
class ProgressDialog(tk.Toplevel):
    """Modal progress dialog"""
    
    def __init__(self, parent, title="Please wait..."):
        super().__init__(parent)
        self.title(title)
        self.geometry("300x100")
        self.resizable(False, False)
        
        # Make modal
        self.transient(parent)
        self.grab_set()
        
        self.label = tk.Label(self, text="Processing...")
        self.label.pack(pady=20)
        
        self.progress = ttk.Progressbar(self, length=250, mode='indeterminate')
        self.progress.pack()
        self.progress.start(10)
        
        # Center on parent
        self.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() // 2) - (self.winfo_width() // 2)
        y = parent.winfo_y() + (parent.winfo_height() // 2) - (self.winfo_height() // 2)
        self.geometry(f"+{x}+{y}")
    
    def update_text(self, text):
        """Update the progress text"""
        self.label.config(text=text)
    
    def close(self):
        """Close the dialog"""
        self.grab_release()
        self.destroy()
```

Usage:
```python
def long_task():
    dialog = ProgressDialog(root, "Loading...")
    
    def worker():
        time.sleep(3)
        root.after(0, dialog.close)
    
    thread = threading.Thread(target=worker)
    thread.daemon = True
    thread.start()
```

---

## 🌐 Real-World Use Cases

### 1. File Operations
- Reading/writing large files
- Searching through files
- Copying/moving files

### 2. Network Operations
- Downloading files
- API requests
- Uploading data

### 3. Data Processing
- Image processing
- Data analysis
- Database operations

### 4. Simulations
- Long calculations
- Game logic
- Real-time updates

---

## ⚠️ Important Rules

### 1. **ONLY the main thread can update GUI widgets**
```python
# ❌ WRONG
def worker():
    label.config(text="Done")  # Can crash!

# ✅ CORRECT
def worker():
    root.after(0, lambda: label.config(text="Done"))
```

### 2. **Use daemon threads for background work**
```python
thread = threading.Thread(target=worker)
thread.daemon = True  # Dies when program exits
thread.start()
```

### 3. **Use Queue for complex data passing**
```python
from queue import Queue
data_queue = Queue()

# In worker thread
data_queue.put(result)

# In main thread
result = data_queue.get()
```

### 4. **Use Events for cancellation**
```python
stop_event = threading.Event()

# In worker
if stop_event.is_set():
    return  # Stop working

# In main thread
stop_event.set()  # Signal to stop
```

---

## 🔍 Common Mistakes

### Mistake 1: Forgetting daemon=True
```python
thread = threading.Thread(target=worker)
thread.start()  # Program won't exit until thread finishes!
```

### Mistake 2: Direct widget access from thread
```python
def worker():
    entry.get()  # Might work, but UNSAFE!
    label.config(text="Done")  # WILL crash eventually
```

### Mistake 3: Not handling exceptions in threads
```python
def worker():
    try:
        # Do work
        risky_operation()
    except Exception as e:
        # Log or report error
        root.after(0, lambda: show_error(str(e)))
```

---

## 📝 Best Practices

1. **Keep threads simple**: One task per thread
2. **Always use `daemon=True`** for background threads
3. **Never update GUI directly from threads**
4. **Use `after()` for simple updates**
5. **Use Queue for complex communication**
6. **Provide visual feedback** (progress bars, status messages)
7. **Allow cancellation** for long operations
8. **Handle errors gracefully**

---

## 🚀 Next Steps

In the next lesson, we'll integrate **databases** with our threaded GUI applications!

---

**Files in this lesson**:
- `01_basic_threading.py` - Simple threading examples
- `02_progress_updates.py` - Real-time progress tracking
- `03_file_operations.py` - Async file handling
- `04_exercise.py` - Build a file downloader with progress
