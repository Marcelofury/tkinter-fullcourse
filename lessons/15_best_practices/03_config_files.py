"""
Lesson 15.3: Configuration Files
Managing application settings with JSON configuration files
"""

import tkinter as tk
from tkinter import ttk, messagebox, colorchooser, font as tkfont
import json
import os

# =============================================================================
# Configuration Manager Class
# =============================================================================

class ConfigManager:
    """Manages application configuration using JSON"""
    
    def __init__(self, config_file='app_config.json'):
        self.config_file = config_file
        self.config = {}
        self.load()
    
    def load(self):
        """Load configuration from file"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r') as f:
                    self.config = json.load(f)
            else:
                # Create default config
                self.config = self.get_defaults()
                self.save()
        except Exception as e:
            print(f"Error loading config: {e}")
            self.config = self.get_defaults()
    
    def save(self):
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False
    
    def get(self, *keys, default=None):
        """Get nested configuration value"""
        value = self.config
        try:
            for key in keys:
                value = value[key]
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, value, *keys):
        """Set nested configuration value"""
        config = self.config
        for key in keys[:-1]:
            if key not in config:
                config[key] = {}
            config = config[key]
        config[keys[-1]] = value
        self.save()
    
    def get_defaults(self):
        """Return default configuration"""
        return {
            "window": {
                "width": 800,
                "height": 600,
                "title": "My Application",
                "geometry": "800x600+100+100"
            },
            "theme": {
                "bg_color": "#f0f0f0",
                "fg_color": "#000000",
                "accent_color": "#3498db",
                "font_family": "Arial",
                "font_size": 11
            },
            "user": {
                "name": "",
                "email": "",
                "auto_save": True,
                "show_tips": True
            },
            "recent_files": []
        }

# =============================================================================
# EXAMPLE 1: Settings Dialog with Config
# =============================================================================

class SettingsDialog:
    def __init__(self, root, config_manager):
        self.window = tk.Toplevel(root)
        self.window.title("Application Settings")
        self.window.geometry("500x550")
        self.window.resizable(False, False)
        self.window.config(bg='white')
        
        self.config = config_manager
        
        # Header
        header = tk.Frame(self.window, bg='#3498db', height=60)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(header, text="⚙️ Settings", font=('Arial', 18, 'bold'),
                bg='#3498db', fg='white').pack(pady=15)
        
        # Notebook (tabs)
        notebook = ttk.Notebook(self.window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Appearance Tab
        appearance_frame = tk.Frame(notebook, bg='white')
        notebook.add(appearance_frame, text="Appearance")
        
        self.create_appearance_settings(appearance_frame)
        
        # User Tab
        user_frame = tk.Frame(notebook, bg='white')
        notebook.add(user_frame, text="User")
        
        self.create_user_settings(user_frame)
        
        # Preferences Tab
        pref_frame = tk.Frame(notebook, bg='white')
        notebook.add(pref_frame, text="Preferences")
        
        self.create_preference_settings(pref_frame)
        
        # Buttons
        btn_frame = tk.Frame(self.window, bg='white')
        btn_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Button(btn_frame, text="Save", command=self.save_settings,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                 width=15, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Cancel", command=self.window.destroy,
                 bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'),
                 width=15, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Reset to Defaults", command=self.reset_defaults,
                 bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'),
                 width=15, cursor='hand2').pack(side=tk.RIGHT, padx=5)
    
    def create_appearance_settings(self, parent):
        """Create appearance settings"""
        # Background Color
        tk.Label(parent, text="Background Color:", bg='white',
                font=('Arial', 10)).grid(row=0, column=0, sticky='w', padx=20, pady=10)
        
        self.bg_color_var = tk.StringVar(value=self.config.get('theme', 'bg_color'))
        
        color_frame = tk.Frame(parent, bg='white')
        color_frame.grid(row=0, column=1, sticky='w', padx=10, pady=10)
        
        self.bg_preview = tk.Label(color_frame, text="    ", 
                                   bg=self.bg_color_var.get(),
                                   relief=tk.SOLID, borderwidth=1, width=5)
        self.bg_preview.pack(side=tk.LEFT, padx=5)
        
        tk.Button(color_frame, text="Choose Color",
                 command=lambda: self.choose_color(self.bg_color_var, self.bg_preview),
                 bg='#3498db', fg='white', cursor='hand2').pack(side=tk.LEFT)
        
        # Accent Color
        tk.Label(parent, text="Accent Color:", bg='white',
                font=('Arial', 10)).grid(row=1, column=0, sticky='w', padx=20, pady=10)
        
        self.accent_color_var = tk.StringVar(value=self.config.get('theme', 'accent_color'))
        
        accent_frame = tk.Frame(parent, bg='white')
        accent_frame.grid(row=1, column=1, sticky='w', padx=10, pady=10)
        
        self.accent_preview = tk.Label(accent_frame, text="    ",
                                       bg=self.accent_color_var.get(),
                                       relief=tk.SOLID, borderwidth=1, width=5)
        self.accent_preview.pack(side=tk.LEFT, padx=5)
        
        tk.Button(accent_frame, text="Choose Color",
                 command=lambda: self.choose_color(self.accent_color_var, self.accent_preview),
                 bg='#3498db', fg='white', cursor='hand2').pack(side=tk.LEFT)
        
        # Font Family
        tk.Label(parent, text="Font Family:", bg='white',
                font=('Arial', 10)).grid(row=2, column=0, sticky='w', padx=20, pady=10)
        
        self.font_family_var = tk.StringVar(value=self.config.get('theme', 'font_family'))
        
        fonts = ['Arial', 'Helvetica', 'Times New Roman', 'Courier New', 'Verdana', 'Georgia']
        ttk.Combobox(parent, textvariable=self.font_family_var, values=fonts,
                    state='readonly', width=20).grid(row=2, column=1, sticky='w', padx=10, pady=10)
        
        # Font Size
        tk.Label(parent, text="Font Size:", bg='white',
                font=('Arial', 10)).grid(row=3, column=0, sticky='w', padx=20, pady=10)
        
        self.font_size_var = tk.IntVar(value=self.config.get('theme', 'font_size'))
        
        tk.Spinbox(parent, from_=8, to=24, textvariable=self.font_size_var,
                  width=10).grid(row=3, column=1, sticky='w', padx=10, pady=10)
    
    def create_user_settings(self, parent):
        """Create user settings"""
        # Name
        tk.Label(parent, text="Your Name:", bg='white',
                font=('Arial', 10)).grid(row=0, column=0, sticky='w', padx=20, pady=10)
        
        self.name_var = tk.StringVar(value=self.config.get('user', 'name'))
        tk.Entry(parent, textvariable=self.name_var, width=30,
                font=('Arial', 10)).grid(row=0, column=1, sticky='w', padx=10, pady=10)
        
        # Email
        tk.Label(parent, text="Email:", bg='white',
                font=('Arial', 10)).grid(row=1, column=0, sticky='w', padx=20, pady=10)
        
        self.email_var = tk.StringVar(value=self.config.get('user', 'email'))
        tk.Entry(parent, textvariable=self.email_var, width=30,
                font=('Arial', 10)).grid(row=1, column=1, sticky='w', padx=10, pady=10)
    
    def create_preference_settings(self, parent):
        """Create preference settings"""
        # Auto Save
        self.auto_save_var = tk.BooleanVar(value=self.config.get('user', 'auto_save'))
        tk.Checkbutton(parent, text="Auto-save files", variable=self.auto_save_var,
                      bg='white', font=('Arial', 10)).grid(row=0, column=0, 
                      sticky='w', padx=20, pady=10)
        
        # Show Tips
        self.show_tips_var = tk.BooleanVar(value=self.config.get('user', 'show_tips'))
        tk.Checkbutton(parent, text="Show tips on startup", variable=self.show_tips_var,
                      bg='white', font=('Arial', 10)).grid(row=1, column=0,
                      sticky='w', padx=20, pady=10)
    
    def choose_color(self, color_var, preview_label):
        """Open color chooser"""
        color = colorchooser.askcolor(initialcolor=color_var.get())
        if color[1]:
            color_var.set(color[1])
            preview_label.config(bg=color[1])
    
    def save_settings(self):
        """Save all settings"""
        # Theme settings
        self.config.set(self.bg_color_var.get(), 'theme', 'bg_color')
        self.config.set(self.accent_color_var.get(), 'theme', 'accent_color')
        self.config.set(self.font_family_var.get(), 'theme', 'font_family')
        self.config.set(self.font_size_var.get(), 'theme', 'font_size')
        
        # User settings
        self.config.set(self.name_var.get(), 'user', 'name')
        self.config.set(self.email_var.get(), 'user', 'email')
        self.config.set(self.auto_save_var.get(), 'user', 'auto_save')
        self.config.set(self.show_tips_var.get(), 'user', 'show_tips')
        
        messagebox.showinfo("Success", "Settings saved successfully!\nRestart app to see changes.")
        self.window.destroy()
    
    def reset_defaults(self):
        """Reset to default settings"""
        if messagebox.askyesno("Reset Settings", 
                              "Reset all settings to defaults?"):
            self.config.config = self.config.get_defaults()
            self.config.save()
            messagebox.showinfo("Success", "Settings reset to defaults!")
            self.window.destroy()

# =============================================================================
# EXAMPLE 2: Application with Config
# =============================================================================

class ConfiguredApplication:
    def __init__(self, root):
        self.root = root
        self.config = ConfigManager()
        
        # Apply window settings
        title = self.config.get('window', 'title', default="My App")
        geometry = self.config.get('window', 'geometry', default="800x600")
        
        root.title(title)
        root.geometry(geometry)
        
        # Apply theme
        bg_color = self.config.get('theme', 'bg_color', default='#f0f0f0')
        root.config(bg=bg_color)
        
        # Header
        tk.Label(root, text="Application with Configuration",
                font=('Arial', 20, 'bold'), bg=bg_color).pack(pady=30)
        
        # Show current settings
        info_frame = tk.LabelFrame(root, text="Current Settings", bg='white',
                                  font=('Arial', 11, 'bold'), padx=20, pady=20)
        info_frame.pack(padx=40, pady=20, fill=tk.BOTH, expand=True)
        
        self.info_text = tk.Text(info_frame, width=60, height=15,
                                font=('Consolas', 10), bg='#2c3e50',
                                fg='#ecf0f1', relief=tk.FLAT)
        self.info_text.pack(fill=tk.BOTH, expand=True)
        
        self.display_config()
        
        # Buttons
        btn_frame = tk.Frame(root, bg=bg_color)
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="⚙️ Open Settings", command=self.open_settings,
                 bg='#3498db', fg='white', font=('Arial', 11, 'bold'),
                 width=18, pady=8, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="🔄 Reload Config", command=self.reload_config,
                 bg='#27ae60', fg='white', font=('Arial', 11, 'bold'),
                 width=18, pady=8, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="📄 View Config File", command=self.view_config_file,
                 bg='#9b59b6', fg='white', font=('Arial', 11, 'bold'),
                 width=18, pady=8, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        # Save window position on close
        root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def display_config(self):
        """Display current configuration"""
        self.info_text.delete('1.0', tk.END)
        
        config_str = json.dumps(self.config.config, indent=2)
        self.info_text.insert('1.0', config_str)
    
    def open_settings(self):
        """Open settings dialog"""
        SettingsDialog(self.root, self.config)
    
    def reload_config(self):
        """Reload configuration"""
        self.config.load()
        self.display_config()
        messagebox.showinfo("Success", "Configuration reloaded!")
    
    def view_config_file(self):
        """Open config file in editor"""
        try:
            if os.path.exists(self.config.config_file):
                os.system(f'notepad {self.config.config_file}' if os.name == 'nt' 
                         else f'xdg-open {self.config.config_file}')
            else:
                messagebox.showinfo("Info", "Config file doesn't exist yet")
        except Exception as e:
            messagebox.showerror("Error", f"Cannot open config file:\n{str(e)}")
    
    def on_closing(self):
        """Save window position before closing"""
        # Save current geometry
        geometry = self.root.geometry()
        self.config.set(geometry, 'window', 'geometry')
        
        self.root.destroy()

# =============================================================================
# MAIN APPLICATION
# =============================================================================

def main():
    root = tk.Tk()
    app = ConfiguredApplication(root)
    root.mainloop()

if __name__ == "__main__":
    main()
