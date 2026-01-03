"""
Lesson 8: Exercise - Complete Settings Manager
===============================================
Create a comprehensive settings dialog application

TASK: Build a settings manager with:
1. Main window showing current settings
2. Button to open settings dialog
3. Settings dialog with:
   - Theme selection (Light/Dark)
   - Color pickers for primary/secondary colors
   - File path selection for backup location
   - Various checkboxes for options
   - Validation before saving
4. Save settings to show in main window
5. Cancel button that discards changes
"""

import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox

root = tk.Tk()
root.title("Settings Manager")
root.geometry("500x400")

# YOUR CODE HERE
# Create the settings manager application

# Global settings dictionary
settings = {
    'theme': 'light',
    'primary_color': '#3498db',
    'secondary_color': '#2ecc71',
    'backup_path': '',
    'auto_backup': True,
    'notifications': True,
    'sound': False
}

# 1. Create main window display showing current settings


# 2. Create "Open Settings" button


# 3. Create settings dialog function with all fields


# 4. Implement color picker buttons


# 5. Implement file path selector


# 6. Validate and save settings


# 7. Update main window display after saving



root.mainloop()

# SOLUTION IS PROVIDED IN THE COMMENTS BELOW
# This exercise combines everything learned in this lesson!
