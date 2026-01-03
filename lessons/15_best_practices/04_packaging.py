"""
Lesson 15.4: Packaging with PyInstaller
Demo application ready for packaging with PyInstaller
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# =============================================================================
# Resource Path Helper for PyInstaller
# =============================================================================

def resource_path(relative_path):
    """
    Get absolute path to resource, works for dev and for PyInstaller.
    
    When PyInstaller creates an executable, it extracts files to a 
    temporary folder and stores the path in sys._MEIPASS.
    """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    
    return os.path.join(base_path, relative_path)

# =============================================================================
# Simple Packagable Application
# =============================================================================

class PackagableApp:
    def __init__(self, root):
        self.root = root
        root.title("PyInstaller Demo App")
        root.geometry("600x500")
        root.resizable(False, False)
        root.config(bg='#ecf0f1')
        
        # Header
        header = tk.Frame(root, bg='#2c3e50', height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(header, text="📦 PyInstaller Demo", 
                font=('Arial', 22, 'bold'),
                bg='#2c3e50', fg='white').pack(pady=20)
        
        # Info Frame
        info_frame = tk.LabelFrame(root, text="Packaging Information",
                                  font=('Arial', 12, 'bold'),
                                  bg='white', padx=20, pady=20)
        info_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # System Info
        tk.Label(info_frame, text="System Information:",
                font=('Arial', 11, 'bold'), bg='white').grid(
                row=0, column=0, sticky='w', pady=5)
        
        info_text = f"""
Platform: {sys.platform}
Python Version: {sys.version.split()[0]}
Executable: {sys.executable}
Frozen: {'Yes (Running as EXE)' if getattr(sys, 'frozen', False) else 'No (Running as script)'}
        """.strip()
        
        tk.Label(info_frame, text=info_text, font=('Consolas', 9),
                bg='#f8f9fa', justify=tk.LEFT, anchor='w',
                relief=tk.SOLID, borderwidth=1, padx=10, pady=10).grid(
                row=1, column=0, sticky='ew', pady=10)
        
        # Instructions
        tk.Label(info_frame, text="How to Package This App:",
                font=('Arial', 11, 'bold'), bg='white').grid(
                row=2, column=0, sticky='w', pady=(20, 5))
        
        instructions = """
1. Install PyInstaller:
   pip install pyinstaller

2. Create single executable:
   pyinstaller --onefile --windowed 04_packaging.py

3. With custom name and icon:
   pyinstaller --onefile --windowed --name "MyApp" --icon=icon.ico 04_packaging.py

4. Include data files:
   pyinstaller --onefile --windowed --add-data "images:images" 04_packaging.py

5. Find executable in 'dist' folder
        """.strip()
        
        inst_text = tk.Text(info_frame, height=12, width=70,
                           font=('Consolas', 9), bg='#2c3e50',
                           fg='#ecf0f1', relief=tk.FLAT, padx=10, pady=10)
        inst_text.insert('1.0', instructions)
        inst_text.config(state='disabled')
        inst_text.grid(row=3, column=0, pady=10)
        
        # Features Demo
        feature_frame = tk.Frame(root, bg='#ecf0f1')
        feature_frame.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        tk.Button(feature_frame, text="Show Message",
                 command=self.show_message, bg='#3498db', fg='white',
                 font=('Arial', 10, 'bold'), width=15,
                 cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(feature_frame, text="Input Dialog",
                 command=self.show_input, bg='#27ae60', fg='white',
                 font=('Arial', 10, 'bold'), width=15,
                 cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(feature_frame, text="About",
                 command=self.show_about, bg='#9b59b6', fg='white',
                 font=('Arial', 10, 'bold'), width=15,
                 cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(feature_frame, text="Exit",
                 command=self.exit_app, bg='#e74c3c', fg='white',
                 font=('Arial', 10, 'bold'), width=15,
                 cursor='hand2').pack(side=tk.LEFT, padx=5)
    
    def show_message(self):
        """Show a simple message"""
        messagebox.showinfo("Hello!", 
            "This app can be packaged into a standalone executable!")
    
    def show_input(self):
        """Show input dialog"""
        from tkinter import simpledialog
        name = simpledialog.askstring("Input", "What's your name?")
        if name:
            messagebox.showinfo("Greeting", f"Hello, {name}!")
    
    def show_about(self):
        """Show about dialog"""
        about_text = """
PyInstaller Demo App
Version 1.0

This application demonstrates how to create
a standalone executable from a Python/Tkinter
application using PyInstaller.

Features:
• Cross-platform compatibility
• No Python installation required
• Single executable file
• Easy distribution
        """.strip()
        
        messagebox.showinfo("About", about_text)
    
    def exit_app(self):
        """Exit application"""
        if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
            self.root.quit()

# =============================================================================
# Advanced Packaging Example with Spec File
# =============================================================================

class SpecFileGenerator:
    """Generate PyInstaller spec file"""
    
    @staticmethod
    def generate_spec(app_name, script_name, icon_path=None, 
                     data_files=None, console=False):
        """
        Generate a PyInstaller spec file.
        
        Args:
            app_name: Name of the executable
            script_name: Main Python script
            icon_path: Path to icon file (optional)
            data_files: List of (source, dest) tuples for data files
            console: Show console window
        """
        
        spec_content = f"""# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['{script_name}'],
    pathex=[],
    binaries=[],
    datas={data_files or []},
    hiddenimports=[],
    hookspath=[],
    hooksconfig={{}},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='{app_name}',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console={console},
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon={f"'{icon_path}'" if icon_path else 'None'},
)
"""
        
        spec_filename = f"{app_name}.spec"
        
        try:
            with open(spec_filename, 'w') as f:
                f.write(spec_content)
            return spec_filename
        except Exception as e:
            print(f"Error generating spec file: {e}")
            return None

# =============================================================================
# Packaging Tips Window
# =============================================================================

class PackagingTipsWindow:
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title("PyInstaller Tips & Tricks")
        self.window.geometry("700x600")
        self.window.config(bg='white')
        
        # Header
        tk.Label(self.window, text="📦 PyInstaller Tips & Best Practices",
                font=('Arial', 16, 'bold'), bg='white').pack(pady=20)
        
        # Notebook
        notebook = ttk.Notebook(self.window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Tips tab
        tips_frame = tk.Frame(notebook, bg='white')
        notebook.add(tips_frame, text="Tips")
        
        tips = """
COMMON ISSUES & SOLUTIONS:

1. Hidden Imports
   Problem: Module not found errors
   Solution: Use --hidden-import flag
   Example: pyinstaller --hidden-import=pkg_name script.py

2. Data Files
   Problem: Images/configs not found
   Solution: Use --add-data flag
   Example: pyinstaller --add-data "images;images" script.py
   Note: Use colon (:) on Linux/Mac, semicolon (;) on Windows

3. Large File Size
   Problem: Executable is too large
   Solutions:
   • Use --exclude-module for unused packages
   • Consider using UPX compression
   • Use virtual environment with only needed packages

4. Antivirus False Positives
   Problem: Antivirus blocks executable
   Solutions:
   • Code-sign your executable
   • Submit to antivirus vendors as false positive
   • Use --windowed flag to avoid console

5. Multiple Files vs Single File
   --onefile: Single executable (slower startup)
   --onedir: Multiple files in folder (faster startup)

6. Console Window
   --windowed: No console (GUI apps)
   --console: Show console (default, good for debugging)
        """.strip()
        
        tips_text = tk.Text(tips_frame, wrap=tk.WORD, font=('Consolas', 9),
                           padx=10, pady=10)
        tips_text.insert('1.0', tips)
        tips_text.config(state='disabled')
        tips_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Commands tab
        cmd_frame = tk.Frame(notebook, bg='white')
        notebook.add(cmd_frame, text="Common Commands")
        
        commands = """
COMMON PYINSTALLER COMMANDS:

Basic:
pyinstaller script.py

Single File:
pyinstaller --onefile script.py

GUI App (no console):
pyinstaller --onefile --windowed script.py

With Icon:
pyinstaller --onefile --icon=app.ico script.py

With Custom Name:
pyinstaller --onefile --name "MyApp" script.py

Include Data Files:
pyinstaller --add-data "data.txt;." script.py

Multiple Data Folders:
pyinstaller --add-data "images;images" --add-data "sounds;sounds" script.py

Hidden Imports:
pyinstaller --hidden-import=module1 --hidden-import=module2 script.py

Exclude Modules:
pyinstaller --exclude-module=tkinter.test script.py

Clean Build:
pyinstaller --clean --onefile script.py

Using Spec File:
pyinstaller myapp.spec

Debug Mode:
pyinstaller --debug=all script.py
        """.strip()
        
        cmd_text = tk.Text(cmd_frame, wrap=tk.WORD, font=('Consolas', 9),
                          padx=10, pady=10, bg='#2c3e50', fg='#ecf0f1')
        cmd_text.insert('1.0', commands)
        cmd_text.config(state='disabled')
        cmd_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Best Practices tab
        bp_frame = tk.Frame(notebook, bg='white')
        notebook.add(bp_frame, text="Best Practices")
        
        best_practices = """
BEST PRACTICES FOR PACKAGING:

1. Version Control
   • Use virtual environment
   • Keep requirements.txt updated
   • Version your builds

2. Testing
   • Test executable on clean machine
   • Test on target OS
   • Test all features work in packaged version

3. File Paths
   • Always use resource_path() helper
   • Don't hardcode absolute paths
   • Use os.path.join() for cross-platform compatibility

4. Dependencies
   • Minimize dependencies
   • Use standard library when possible
   • Document all requirements

5. Error Handling
   • Log errors to file
   • Provide helpful error messages
   • Handle missing resources gracefully

6. Distribution
   • Create installer (NSIS, Inno Setup)
   • Provide README
   • Include license
   • Code-sign for Windows/Mac

7. Updates
   • Plan update mechanism
   • Version your application
   • Keep changelog

8. Security
   • Don't include passwords in code
   • Use environment variables
   • Encrypt sensitive data
        """.strip()
        
        bp_text = tk.Text(bp_frame, wrap=tk.WORD, font=('Consolas', 9),
                         padx=10, pady=10)
        bp_text.insert('1.0', best_practices)
        bp_text.config(state='disabled')
        bp_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# =============================================================================
# MAIN APPLICATION
# =============================================================================

def main():
    root = tk.Tk()
    
    # Main app
    app = PackagableApp(root)
    
    # Add tips button
    tips_btn = tk.Button(root, text="📖 View Packaging Tips",
                        command=lambda: PackagingTipsWindow(root),
                        bg='#f39c12', fg='white',
                        font=('Arial', 10, 'bold'),
                        cursor='hand2', pady=5)
    tips_btn.pack(pady=(0, 10))
    
    root.mainloop()

if __name__ == "__main__":
    main()
