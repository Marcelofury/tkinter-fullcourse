"""
Lesson 12.1: Basic Threading
Preventing GUI freeze with background threads
"""

import tkinter as tk
from tkinter import messagebox
import threading
import time

# =============================================================================
# EXAMPLE 1: The Problem - Frozen GUI
# =============================================================================

def demo_frozen_gui():
    """Demonstrate how long operations freeze the GUI"""
    root = tk.Tk()
    root.title("Example 1: Frozen GUI (The Problem)")
    root.geometry("400x200")
    
    label = tk.Label(root, text="Click the button and try to close the window...", 
                     font=('Arial', 11))
    label.pack(pady=20)
    
    def slow_operation():
        """This will FREEZE the entire GUI for 5 seconds!"""
        label.config(text="Working... (GUI is frozen!)", fg='red')
        time.sleep(5)  # Simulates long operation
        label.config(text="Done! (But you couldn't do anything else)", fg='green')
    
    btn = tk.Button(root, text="Run Slow Operation (Freezes GUI)", 
                    command=slow_operation, bg='#e74c3c', fg='white', 
                    font=('Arial', 12, 'bold'), pady=10)
    btn.pack(pady=20)
    
    tk.Label(root, text="⚠️ While running, you can't even close the window!", 
             fg='red', font=('Arial', 9, 'italic')).pack()
    
    root.mainloop()


# =============================================================================
# EXAMPLE 2: The Solution - Threading
# =============================================================================

def demo_threaded_gui():
    """Demonstrate responsive GUI using threading"""
    root = tk.Tk()
    root.title("Example 2: Responsive GUI (The Solution)")
    root.geometry("400x250")
    
    label = tk.Label(root, text="The window stays responsive during long operations!", 
                     font=('Arial', 11))
    label.pack(pady=20)
    
    status_label = tk.Label(root, text="Ready", font=('Arial', 10), fg='blue')
    status_label.pack()
    
    def slow_operation_threaded():
        """Run in background thread - GUI stays responsive!"""
        def worker():
            # This runs in a separate thread
            time.sleep(5)
            # Schedule GUI update in main thread
            root.after(0, lambda: status_label.config(text="Complete!", fg='green'))
            root.after(0, lambda: btn.config(state=tk.NORMAL))
        
        # Update UI before starting
        status_label.config(text="Working... (but GUI is responsive!)", fg='orange')
        btn.config(state=tk.DISABLED)
        
        # Start background thread
        thread = threading.Thread(target=worker)
        thread.daemon = True  # Thread dies when program exits
        thread.start()
    
    btn = tk.Button(root, text="Run Slow Operation (Non-Blocking)", 
                    command=slow_operation_threaded, bg='#27ae60', fg='white', 
                    font=('Arial', 12, 'bold'), pady=10)
    btn.pack(pady=20)
    
    tk.Label(root, text="✅ Try closing the window or clicking other buttons!", 
             fg='green', font=('Arial', 9, 'italic')).pack()
    
    # Add a counter to prove GUI is responsive
    counter_label = tk.Label(root, text="Counter: 0", font=('Arial', 9))
    counter_label.pack(pady=10)
    
    counter = [0]
    def update_counter():
        counter[0] += 1
        counter_label.config(text=f"Counter: {counter[0]}")
        root.after(100, update_counter)
    
    update_counter()
    
    root.mainloop()


# =============================================================================
# EXAMPLE 3: Multiple Concurrent Tasks
# =============================================================================

def demo_multiple_threads():
    """Run multiple background tasks simultaneously"""
    root = tk.Tk()
    root.title("Example 3: Multiple Concurrent Tasks")
    root.geometry("500x400")
    
    tk.Label(root, text="Run Multiple Tasks Simultaneously", 
             font=('Arial', 14, 'bold')).pack(pady=20)
    
    # Task status labels
    task_frame = tk.Frame(root)
    task_frame.pack(pady=20)
    
    task_labels = {}
    for i in range(1, 4):
        frame = tk.Frame(task_frame)
        frame.pack(pady=5)
        
        tk.Label(frame, text=f"Task {i}:", width=10, anchor='e').pack(side=tk.LEFT)
        label = tk.Label(frame, text="Not started", width=30, anchor='w', fg='grey')
        label.pack(side=tk.LEFT)
        task_labels[i] = label
    
    def run_task(task_id, duration):
        """Simulate a task that takes 'duration' seconds"""
        def worker():
            # Update status: working
            root.after(0, lambda: task_labels[task_id].config(
                text=f"Working ({duration}s)...", fg='orange'))
            
            # Simulate work
            time.sleep(duration)
            
            # Update status: complete
            root.after(0, lambda: task_labels[task_id].config(
                text="✅ Complete!", fg='green'))
        
        thread = threading.Thread(target=worker)
        thread.daemon = True
        thread.start()
    
    def start_all_tasks():
        """Start all three tasks at once"""
        run_task(1, 2)  # Task 1: 2 seconds
        run_task(2, 4)  # Task 2: 4 seconds
        run_task(3, 3)  # Task 3: 3 seconds
        
        messagebox.showinfo("Started", "All tasks started!\nThey run in parallel.")
    
    tk.Button(root, text="Start All Tasks (Parallel)", 
              command=start_all_tasks, bg='#3498db', fg='white', 
              font=('Arial', 12, 'bold'), pady=10).pack(pady=20)
    
    tk.Label(root, text="Notice: Tasks complete at different times!", 
             font=('Arial', 9, 'italic'), fg='blue').pack()
    
    root.mainloop()


# =============================================================================
# EXAMPLE 4: Thread-Safe Updates with after()
# =============================================================================

def demo_safe_updates():
    """Demonstrate safe GUI updates from threads"""
    root = tk.Tk()
    root.title("Example 4: Thread-Safe GUI Updates")
    root.geometry("450x300")
    
    tk.Label(root, text="Counting from Background Thread", 
             font=('Arial', 14, 'bold')).pack(pady=20)
    
    count_label = tk.Label(root, text="0", font=('Arial', 48, 'bold'), fg='blue')
    count_label.pack(pady=20)
    
    is_running = [False]
    
    def count_worker():
        """Worker thread that counts to 100"""
        for i in range(1, 101):
            if not is_running[0]:
                break
            
            # ✅ SAFE: Schedule GUI update in main thread
            root.after(0, lambda num=i: count_label.config(text=str(num)))
            
            # ❌ UNSAFE: Direct update (commented out)
            # count_label.config(text=str(i))  # Don't do this!
            
            time.sleep(0.05)
        
        root.after(0, lambda: count_label.config(fg='green'))
        root.after(0, lambda: start_btn.config(state=tk.NORMAL))
        root.after(0, lambda: stop_btn.config(state=tk.DISABLED))
        is_running[0] = False
    
    def start_counting():
        """Start the counter"""
        if not is_running[0]:
            is_running[0] = True
            count_label.config(fg='blue')
            start_btn.config(state=tk.DISABLED)
            stop_btn.config(state=tk.NORMAL)
            
            thread = threading.Thread(target=count_worker)
            thread.daemon = True
            thread.start()
    
    def stop_counting():
        """Stop the counter"""
        is_running[0] = False
    
    def reset_counter():
        """Reset to zero"""
        is_running[0] = False
        count_label.config(text="0", fg='blue')
        start_btn.config(state=tk.NORMAL)
        stop_btn.config(state=tk.DISABLED)
    
    # Control buttons
    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=20)
    
    start_btn = tk.Button(btn_frame, text="▶ Start", command=start_counting, 
                          bg='#27ae60', fg='white', width=10, font=('Arial', 11, 'bold'))
    start_btn.pack(side=tk.LEFT, padx=5)
    
    stop_btn = tk.Button(btn_frame, text="⏸ Stop", command=stop_counting, 
                         bg='#e67e22', fg='white', width=10, state=tk.DISABLED,
                         font=('Arial', 11, 'bold'))
    stop_btn.pack(side=tk.LEFT, padx=5)
    
    tk.Button(btn_frame, text="↻ Reset", command=reset_counter, 
              bg='#95a5a6', fg='white', width=10, font=('Arial', 11, 'bold')).pack(side=tk.LEFT, padx=5)
    
    root.mainloop()


# =============================================================================
# MAIN MENU
# =============================================================================

def main():
    """Main menu to select examples"""
    root = tk.Tk()
    root.title("Lesson 12.1: Basic Threading")
    root.geometry("500x450")
    root.config(bg='white')
    
    tk.Label(root, text="Threading Examples", font=('Arial', 20, 'bold'), 
             bg='white').pack(pady=30)
    
    examples = [
        ("1. The Problem: Frozen GUI", demo_frozen_gui, 
         "See how long operations freeze the entire window"),
        ("2. The Solution: Threading", demo_threaded_gui, 
         "Same operation but GUI stays responsive"),
        ("3. Multiple Concurrent Tasks", demo_multiple_threads, 
         "Run several tasks at the same time"),
        ("4. Thread-Safe Updates", demo_safe_updates, 
         "Safely update GUI from background threads")
    ]
    
    for title, command, description in examples:
        frame = tk.Frame(root, bg='white')
        frame.pack(fill=tk.X, padx=40, pady=10)
        
        btn = tk.Button(frame, text=title, command=command, 
                       bg='#3498db', fg='white', font=('Arial', 11, 'bold'),
                       cursor='hand2', width=30, anchor='w', pady=8)
        btn.pack(fill=tk.X)
        
        tk.Label(frame, text=description, bg='white', fg='grey', 
                font=('Arial', 9, 'italic')).pack(anchor='w', padx=10)
    
    tk.Label(root, text="Click any button to see that example in a new window", 
             bg='white', fg='#7f8c8d', font=('Arial', 9)).pack(pady=20)
    
    root.mainloop()


if __name__ == "__main__":
    main()
