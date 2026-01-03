# Lesson 11: Custom Widgets

## 🎯 Learning Objectives
- Create custom reusable widgets by inheriting from existing widgets
- Encapsulate complex functionality into single components
- Build widget libraries for consistent UI
- Understand widget composition and inheritance patterns

---

## 📚 What Are Custom Widgets?

Custom widgets are classes that **inherit** from existing Tkinter widgets and add your own functionality. Instead of repeating the same code, you create a component once and reuse it everywhere.

### Why Create Custom Widgets?

1. **Reusability**: Write once, use many times
2. **Encapsulation**: Hide complexity inside the widget
3. **Consistency**: All instances look and behave the same
4. **Maintainability**: Change in one place affects all instances
5. **Professionalism**: Clean, organized, object-oriented code

---

## 🏗️ Widget Inheritance Patterns

### Pattern 1: Inheriting from Frame

Most custom widgets inherit from `Frame` and contain other widgets inside:

```python
class LabeledEntry(tk.Frame):
    def __init__(self, parent, label_text):
        super().__init__(parent)
        
        self.label = tk.Label(self, text=label_text)
        self.label.pack(side=tk.LEFT)
        
        self.entry = tk.Entry(self)
        self.entry.pack(side=tk.LEFT)
    
    def get(self):
        """Get the entry value"""
        return self.entry.get()
    
    def set(self, value):
        """Set the entry value"""
        self.entry.delete(0, tk.END)
        self.entry.insert(0, value)
```

**Usage**:
```python
# Instead of creating Label + Entry every time:
labeled_entry = LabeledEntry(root, "Name:")
labeled_entry.pack()
```

### Pattern 2: Inheriting from Specific Widgets

Inherit from a specific widget to enhance it:

```python
class PlaceholderEntry(tk.Entry):
    """Entry widget with placeholder text"""
    def __init__(self, parent, placeholder="", *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        
        self.placeholder = placeholder
        self.placeholder_color = 'grey'
        self.default_fg_color = self['fg']
        
        self.bind("<FocusIn>", self._on_focus_in)
        self.bind("<FocusOut>", self._on_focus_out)
        
        self._put_placeholder()
    
    def _put_placeholder(self):
        self.insert(0, self.placeholder)
        self['fg'] = self.placeholder_color
    
    def _on_focus_in(self, event):
        if self['fg'] == self.placeholder_color:
            self.delete(0, tk.END)
            self['fg'] = self.default_fg_color
    
    def _on_focus_out(self, event):
        if not self.get():
            self._put_placeholder()
```

---

## 🔧 Common Custom Widget Types

### 1. Labeled Input Widgets

Combine labels with inputs for cleaner forms:
- `LabeledEntry`: Label + Entry
- `LabeledSpinbox`: Label + Spinbox
- `LabeledCombobox`: Label + Combobox

### 2. Enhanced Input Widgets

Add functionality to existing widgets:
- `PlaceholderEntry`: Entry with placeholder text
- `NumericEntry`: Only accepts numbers
- `DateEntry`: Date picker widget
- `AutocompleteEntry`: Entry with suggestions

### 3. Composite Widgets

Combine multiple widgets into one component:
- `ColorPicker`: Grid of color buttons
- `RatingWidget`: Star rating system
- `ToolbarButton`: Icon + text button
- `StatusBar`: Multi-section status display

### 4. Specialized Widgets

Create domain-specific widgets:
- `LoginForm`: Username + Password + Buttons
- `SearchBar`: Entry + Search button + Clear
- `MediaControls`: Play/Pause/Stop/Volume
- `PaginationControls`: Previous/Next/Page number

---

## 💡 Key Concepts

### 1. The `__init__` Method

Always call the parent's `__init__`:

```python
class MyWidget(tk.Frame):
    def __init__(self, parent, **kwargs):
        # Call parent constructor
        super().__init__(parent, **kwargs)
        
        # Your custom initialization
        self._create_widgets()
```

### 2. Public Methods

Provide methods to interact with your widget:

```python
class Counter(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.count = 0
        # ... create widgets ...
    
    def get_value(self):
        """Public method to get current count"""
        return self.count
    
    def reset(self):
        """Public method to reset counter"""
        self.count = 0
        self._update_display()
```

### 3. Private Methods

Use underscore prefix for internal methods:

```python
class MyWidget(tk.Frame):
    def _create_widgets(self):
        """Private method for internal use"""
        pass
    
    def _update_ui(self):
        """Private method for internal use"""
        pass
```

### 4. Properties and Configuration

Make your widget configurable:

```python
class MyButton(tk.Button):
    def __init__(self, parent, **kwargs):
        # Set defaults
        kwargs.setdefault('bg', 'blue')
        kwargs.setdefault('fg', 'white')
        kwargs.setdefault('font', ('Arial', 12))
        
        super().__init__(parent, **kwargs)
```

---

## 🎨 Best Practices

### 1. Keep It Simple
- One widget = One responsibility
- Don't make widgets too complex

### 2. Provide Clear API
- Clear method names (`get_value`, not `gv`)
- Document parameters and return values
- Provide examples in docstrings

### 3. Handle Edge Cases
- Validate inputs
- Handle empty values
- Prevent errors

### 4. Make It Configurable
- Allow customization through parameters
- Support standard widget options
- Use sensible defaults

### 5. Follow Tkinter Conventions
- Use similar method names (`get()`, `set()`)
- Support standard options (`bg`, `fg`, etc.)
- Inherit from appropriate base classes

---

## 🔍 Example Structure

Complete custom widget template:

```python
class MyCustomWidget(tk.Frame):
    """
    A custom widget that does X, Y, Z.
    
    Args:
        parent: The parent widget
        option1: Description of option1
        option2: Description of option2
    """
    
    def __init__(self, parent, option1=None, option2=None, **kwargs):
        # Initialize parent
        super().__init__(parent, **kwargs)
        
        # Store configuration
        self.option1 = option1
        self.option2 = option2
        
        # Initialize variables
        self._internal_var = None
        
        # Create UI
        self._create_widgets()
        self._create_layout()
        self._bind_events()
    
    def _create_widgets(self):
        """Create child widgets"""
        self.widget1 = tk.Label(self, text="...")
        self.widget2 = tk.Button(self, text="...")
    
    def _create_layout(self):
        """Arrange widgets"""
        self.widget1.pack()
        self.widget2.pack()
    
    def _bind_events(self):
        """Bind event handlers"""
        self.widget2.config(command=self._on_click)
    
    def _on_click(self):
        """Private event handler"""
        pass
    
    def get_value(self):
        """Public method to get value"""
        return self._internal_var
    
    def set_value(self, value):
        """Public method to set value"""
        self._internal_var = value
        self._update_display()
    
    def _update_display(self):
        """Private method to update UI"""
        pass
```

---

## 🎯 Common Use Cases

### 1. Form Building
Create labeled inputs that are easy to use:
```python
name_field = LabeledEntry(form, "Name:")
email_field = LabeledEntry(form, "Email:")
phone_field = LabeledEntry(form, "Phone:")
```

### 2. Toolbars
Create consistent toolbar buttons:
```python
save_btn = ToolbarButton(toolbar, "Save", icon_save, cmd=save)
open_btn = ToolbarButton(toolbar, "Open", icon_open, cmd=open)
```

### 3. Settings Panels
Build reusable setting controls:
```python
volume_setting = SliderSetting(settings, "Volume", 0, 100)
brightness_setting = SliderSetting(settings, "Brightness", 0, 100)
```

### 4. Data Display
Create custom displays:
```python
user_card = UserCard(container, user_data)
product_tile = ProductTile(grid, product_data)
```

---

## 📝 Practice Exercises

After completing the examples, try creating:

1. **PasswordStrengthEntry**: Entry that shows password strength
2. **ColorButton**: Button that opens color picker and changes its color
3. **ToggleSwitch**: iOS-style toggle switch
4. **ProgressCard**: Card showing task name + progress bar
5. **TagInput**: Entry that creates tag bubbles as you type

---

## 🚀 Next Steps

In the next lesson, we'll learn about **Threading and Async Operations** to keep our custom widgets responsive during long operations!

---

**Files in this lesson**:
- `01_basic_custom_widgets.py` - Simple custom widget examples
- `02_enhanced_widgets.py` - Enhanced versions of standard widgets
- `03_composite_widgets.py` - Complex composite widgets
- `04_exercise.py` - Build a login form with custom widgets
