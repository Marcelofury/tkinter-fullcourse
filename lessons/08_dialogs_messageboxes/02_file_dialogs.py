"""
Lesson 8: File Dialogs
=======================
Opening, saving files and selecting directories
"""

import tkinter as tk
from tkinter import filedialog, messagebox

root = tk.Tk()
root.title("File Dialogs")
root.geometry("600x500")

result_text = tk.Text(root, height=10, font=("Courier", 10), wrap=tk.WORD)
result_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
result_text.insert("1.0", "File dialog results will appear here...\\n")

def log(message):
    result_text.insert(tk.END, f"\\n{message}")
    result_text.see(tk.END)

# ===== OPEN FILE =====
frame1 = tk.LabelFrame(root, text="Open Files", padx=15, pady=10)
frame1.pack(padx=20, pady=5, fill=tk.X)

def open_single_file():
    filename = filedialog.askopenfilename(
        title="Select a file",
        filetypes=[
            ("Text files", "*.txt"),
            ("Python files", "*.py"),
            ("All files", "*.*")
        ]
    )
    if filename:
        log(f"Selected file: {filename}")
        try:
            with open(filename, 'r') as f:
                content = f.read()
            log(f"File size: {len(content)} characters")
        except Exception as e:
            log(f"Error reading file: {e}")
    else:
        log("No file selected")

def open_multiple_files():
    filenames = filedialog.askopenfilenames(
        title="Select multiple files",
        filetypes=[("All files", "*.*")]
    )
    if filenames:
        log(f"Selected {len(filenames)} files:")
        for filename in filenames:
            log(f"  - {filename}")
    else:
        log("No files selected")

tk.Button(frame1, text="Open Single File", command=open_single_file, 
         width=20).pack(side=tk.LEFT, padx=5)
tk.Button(frame1, text="Open Multiple Files", command=open_multiple_files, 
         width=20).pack(side=tk.LEFT, padx=5)

# ===== SAVE FILE =====
frame2 = tk.LabelFrame(root, text="Save Files", padx=15, pady=10)
frame2.pack(padx=20, pady=5, fill=tk.X)

def save_file():
    filename = filedialog.asksaveasfilename(
        title="Save file as",
        defaultextension=".txt",
        filetypes=[
            ("Text files", "*.txt"),
            ("Python files", "*.py"),
            ("All files", "*.*")
        ]
    )
    if filename:
        log(f"Save location: {filename}")
        try:
            with open(filename, 'w') as f:
                f.write("This is saved content!\\nCreated from Tkinter app.")
            messagebox.showinfo("Success", "File saved successfully!")
            log("File saved successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file:\\n{e}")
            log(f"Error: {e}")
    else:
        log("Save cancelled")

tk.Button(frame2, text="Save File As...", command=save_file, 
         width=20, bg="#2ecc71", fg="white").pack(padx=5)

# ===== SELECT DIRECTORY =====
frame3 = tk.LabelFrame(root, text="Select Directory", padx=15, pady=10)
frame3.pack(padx=20, pady=5, fill=tk.X)

def select_directory():
    directory = filedialog.askdirectory(
        title="Select a folder",
        initialdir="/"
    )
    if directory:
        log(f"Selected directory: {directory}")
        import os
        files = os.listdir(directory)
        log(f"Contains {len(files)} items")
    else:
        log("No directory selected")

tk.Button(frame3, text="Select Folder", command=select_directory, 
         width=20, bg="#3498db", fg="white").pack(padx=5)

# ===== PRACTICAL EXAMPLE =====
frame4 = tk.LabelFrame(root, text="Practical: Load and Display", padx=15, pady=10)
frame4.pack(padx=20, pady=5, fill=tk.X)

def load_and_display():
    filename = filedialog.askopenfilename(
        title="Select text file to display",
        filetypes=[("Text files", "*.txt"), ("Python files", "*.py"), ("All files", "*.*")]
    )
    if filename:
        try:
            with open(filename, 'r') as f:
                content = f.read()
            
            # Create new window to display content
            display_window = tk.Toplevel(root)
            display_window.title(f"Viewing: {filename}")
            display_window.geometry("600x400")
            
            text_display = tk.Text(display_window, wrap=tk.WORD, font=("Courier", 10))
            scrollbar = tk.Scrollbar(display_window, command=text_display.yview)
            text_display.config(yscrollcommand=scrollbar.set)
            
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            text_display.pack(fill=tk.BOTH, expand=True)
            
            text_display.insert("1.0", content)
            text_display.config(state=tk.DISABLED)  # Read-only
            
            log(f"Displayed file: {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file:\\n{e}")
            log(f"Error: {e}")

tk.Button(frame4, text="Load and Display File", command=load_and_display, 
         width=25, bg="#9b59b6", fg="white").pack(padx=5)

root.mainloop()
