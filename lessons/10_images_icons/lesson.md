# Lesson 10: Images and Icons

## Working with Images in Tkinter

Tkinter supports images through **PhotoImage** (built-in, limited formats) and **PIL/Pillow** (recommended, supports many formats).

## PhotoImage (Built-in)

Supports only GIF and PGM/PPM formats:

```python
import tkinter as tk

root = tk.Tk()
photo = tk.PhotoImage(file="image.gif")
label = tk.Label(root, image=photo)
label.pack()

# Keep reference!
label.image = photo

root.mainloop()
```

⚠️ **Important:** Always keep a reference to PhotoImage, or it will be garbage collected!

## PIL/Pillow (Recommended)

**Pillow** supports JPG, PNG, BMP, and many other formats.

### Installation
```bash
pip install Pillow
```

### Basic Usage
```python
from PIL import Image, ImageTk
import tkinter as tk

root = tk.Tk()

# Load image
img = Image.open("photo.jpg")

# Convert to PhotoImage
photo = ImageTk.PhotoImage(img)

# Display
label = tk.Label(root, image=photo)
label.pack()

# Keep reference!
label.image = photo

root.mainloop()
```

## Image Manipulation

### Resize
```python
img = Image.open("photo.jpg")
img = img.resize((300, 200))  # Width, height
photo = ImageTk.PhotoImage(img)
```

### Maintain Aspect Ratio
```python
def resize_with_aspect(img, max_width, max_height):
    img.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
    return img

img = Image.open("photo.jpg")
img = resize_with_aspect(img, 400, 400)
```

### Rotate
```python
img = img.rotate(90)  # Degrees
img = img.rotate(45, expand=True)  # Expand to fit
```

### Flip
```python
from PIL import ImageOps

img = ImageOps.mirror(img)  # Horizontal flip
img = ImageOps.flip(img)    # Vertical flip
```

### Crop
```python
# (left, top, right, bottom)
img = img.crop((100, 100, 400, 400))
```

### Convert to Grayscale
```python
img = img.convert("L")  # Grayscale
img = img.convert("RGB")  # Color
```

### Apply Filters
```python
from PIL import ImageFilter

img = img.filter(ImageFilter.BLUR)
img = img.filter(ImageFilter.SHARPEN)
img = img.filter(ImageFilter.EDGE_ENHANCE)
img = img.filter(ImageFilter.CONTOUR)
```

### Brightness/Contrast
```python
from PIL import ImageEnhance

enhancer = ImageEnhance.Brightness(img)
img = enhancer.enhance(1.5)  # 1.5x brighter

enhancer = ImageEnhance.Contrast(img)
img = enhancer.enhance(1.3)  # More contrast
```

## Images in Canvas

```python
canvas = tk.Canvas(root, width=600, height=400)
canvas.pack()

img = Image.open("photo.jpg")
photo = ImageTk.PhotoImage(img)

# Create image on canvas
canvas.create_image(100, 100, image=photo, anchor=tk.NW)

# Keep reference!
canvas.image = photo
```

## Image Buttons

```python
icon = Image.open("icon.png").resize((32, 32))
photo = ImageTk.PhotoImage(icon)

button = tk.Button(root, image=photo, command=callback)
button.pack()
button.image = photo  # Keep reference!

# With text
button = tk.Button(root, text="Open", image=photo, compound=tk.LEFT, command=callback)
```

## Creating Icons Programmatically

```python
from PIL import Image, ImageDraw

# Create blank image
img = Image.new('RGB', (64, 64), color='white')
draw = ImageDraw.Draw(img)

# Draw shapes
draw.rectangle([10, 10, 54, 54], fill='blue', outline='darkblue', width=2)
draw.ellipse([20, 20, 44, 44], fill='red')

# Save
img.save("custom_icon.png")

# Use in Tkinter
photo = ImageTk.PhotoImage(img)
label = tk.Label(root, image=photo)
label.pack()
label.image = photo
```

## Image Gallery Pattern

```python
import os
from PIL import Image, ImageTk

class ImageGallery:
    def __init__(self, root, folder_path):
        self.root = root
        self.images = []
        self.current_index = 0
        
        # Load all images from folder
        for filename in os.listdir(folder_path):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
                img_path = os.path.join(folder_path, filename)
                self.images.append(img_path)
        
        # Display first image
        self.label = tk.Label(root)
        self.label.pack()
        
        if self.images:
            self.show_image(0)
    
    def show_image(self, index):
        if 0 <= index < len(self.images):
            img = Image.open(self.images[index])
            img.thumbnail((800, 600))
            photo = ImageTk.PhotoImage(img)
            
            self.label.config(image=photo)
            self.label.image = photo
            self.current_index = index
```

## Loading Images Asynchronously

For large images, load in background to prevent freezing:

```python
import threading
from PIL import Image, ImageTk

def load_image_thread(path, callback):
    def load():
        img = Image.open(path)
        img.thumbnail((800, 600))
        callback(img)
    
    thread = threading.Thread(target=load)
    thread.daemon = True
    thread.start()

def display_loaded_image(img):
    photo = ImageTk.PhotoImage(img)
    label.config(image=photo)
    label.image = photo

# Usage
load_image_thread("large_image.jpg", display_loaded_image)
```

## Handling Missing Images

```python
def load_image_safe(path, default_size=(100, 100)):
    try:
        img = Image.open(path)
        return ImageTk.PhotoImage(img)
    except:
        # Create placeholder
        img = Image.new('RGB', default_size, color='lightgray')
        draw = ImageDraw.Draw(img)
        draw.text((10, 10), "No Image", fill='black')
        return ImageTk.PhotoImage(img)

photo = load_image_safe("maybe_missing.jpg")
```

## Animated GIFs

```python
from PIL import Image, ImageTk

class AnimatedGIF:
    def __init__(self, label, gif_path):
        self.label = label
        self.frames = []
        
        # Load all frames
        img = Image.open(gif_path)
        try:
            while True:
                self.frames.append(ImageTk.PhotoImage(img.copy()))
                img.seek(len(self.frames))
        except EOFError:
            pass
        
        self.current_frame = 0
        self.animate()
    
    def animate(self):
        if self.frames:
            self.label.config(image=self.frames[self.current_frame])
            self.current_frame = (self.current_frame + 1) % len(self.frames)
            self.label.after(100, self.animate)

# Usage
label = tk.Label(root)
label.pack()
AnimatedGIF(label, "animation.gif")
```

## Best Practices

✅ **Keep references** - Always store PhotoImage references  
✅ **Resize large images** - Don't display huge images directly  
✅ **Use thumbnails** - For galleries and previews  
✅ **Handle errors** - Check if files exist  
✅ **Compress when saving** - Use appropriate quality settings  
✅ **Use correct format** - PNG for transparency, JPEG for photos  

## Common Image Operations

```python
# Open
img = Image.open("photo.jpg")

# Get info
print(img.size)      # (width, height)
print(img.format)    # JPEG, PNG, etc.
print(img.mode)      # RGB, RGBA, L, etc.

# Resize
img = img.resize((400, 300))

# Save
img.save("output.png")
img.save("output.jpg", quality=85)  # JPEG quality 0-100

# Copy
img_copy = img.copy()

# Paste
img.paste(other_img, (x, y))
```

## Exercise

Create an image viewer application with:
1. File menu to open images
2. Display image in canvas
3. Zoom in/out buttons
4. Rotate left/right buttons
5. Apply filters (grayscale, blur, etc.)
6. Save edited image
7. Navigation (prev/next) if multiple images

Check `10_exercise.py`!

## Key Takeaways

✅ Use PIL/Pillow for full image support  
✅ Always keep PhotoImage references  
✅ Resize large images before displaying  
✅ PIL provides powerful image manipulation  
✅ Canvas works well for image display  

---

**Next Section**: Advanced Lessons (11-15) →
