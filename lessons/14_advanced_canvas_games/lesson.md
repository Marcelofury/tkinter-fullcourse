# Lesson 14: Advanced Canvas & Game Development

## 🎯 Learning Objectives
- Create smooth animations with Canvas
- Implement collision detection
- Build simple games with Tkinter
- Handle game states and scoring
- Create sprite-based animations

---

## 🎮 Why Games with Tkinter?

Games are excellent for learning because they require:
- **Event handling** - Keyboard/mouse input
- **Animation loops** - Smooth movement
- **Collision detection** - Object interaction
- **State management** - Game states
- **Real-time updates** - Fast rendering

---

## 🔄 Animation Basics

### Animation Loop Pattern

```python
class GameAnimation:
    def __init__(self, root):
        self.canvas = tk.Canvas(root, width=600, height=400)
        self.canvas.pack()
        
        # Game state
        self.running = True
        self.x = 50
        self.y = 50
        
        # Create object
        self.ball = self.canvas.create_oval(
            self.x, self.y, self.x+30, self.y+30, fill='red'
        )
        
        # Start animation
        self.animate()
    
    def animate(self):
        if self.running:
            # Update position
            self.x += 2
            
            # Move on canvas
            self.canvas.coords(self.ball, 
                self.x, self.y, self.x+30, self.y+30)
            
            # Repeat after 16ms (≈60 FPS)
            self.canvas.after(16, self.animate)
```

### Frame Rate Control

- **60 FPS**: `after(16, ...)` - Smooth animations
- **30 FPS**: `after(33, ...)` - Decent performance
- **24 FPS**: `after(42, ...)` - Minimum smooth

---

## 💥 Collision Detection

### Boundary Collision

```python
def check_wall_collision(self):
    x1, y1, x2, y2 = self.canvas.coords(self.ball)
    
    # Left/Right walls
    if x1 <= 0 or x2 >= self.canvas_width:
        self.dx *= -1  # Reverse direction
    
    # Top/Bottom walls
    if y1 <= 0 or y2 >= self.canvas_height:
        self.dy *= -1
```

### Object-to-Object Collision

```python
def check_collision(obj1, obj2):
    """Check if two rectangles collide"""
    x1, y1, x2, y2 = canvas.coords(obj1)
    ox1, oy1, ox2, oy2 = canvas.coords(obj2)
    
    # Rectangle collision detection
    if (x1 < ox2 and x2 > ox1 and 
        y1 < oy2 and y2 > oy1):
        return True
    return False
```

### Distance-Based Collision (Circles)

```python
import math

def circle_collision(x1, y1, r1, x2, y2, r2):
    """Check if two circles collide"""
    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)
    return distance < (r1 + r2)
```

---

## 🎮 Game States

```python
class Game:
    MENU = 'menu'
    PLAYING = 'playing'
    PAUSED = 'paused'
    GAME_OVER = 'game_over'
    
    def __init__(self):
        self.state = self.MENU
        self.score = 0
    
    def update(self):
        if self.state == self.PLAYING:
            self.update_game()
        elif self.state == self.MENU:
            self.show_menu()
        elif self.state == self.GAME_OVER:
            self.show_game_over()
```

---

## 🏃 Keyboard Controls

```python
def setup_controls(self):
    self.canvas.bind('<Left>', lambda e: self.move_left())
    self.canvas.bind('<Right>', lambda e: self.move_right())
    self.canvas.bind('<space>', lambda e: self.jump())
    self.canvas.focus_set()

def move_left(self):
    self.player_dx = -5

def move_right(self):
    self.player_dx = 5
```

---

## 🎨 Sprite Management

```python
class Sprite:
    def __init__(self, canvas, x, y, width, height, color):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.dx = 0
        self.dy = 0
        
        self.id = canvas.create_rectangle(
            x, y, x+width, y+height, fill=color
        )
    
    def move(self):
        self.x += self.dx
        self.y += self.dy
        self.canvas.coords(self.id, 
            self.x, self.y, 
            self.x + self.width, 
            self.y + self.height
        )
    
    def get_bounds(self):
        return (self.x, self.y, 
                self.x + self.width, 
                self.y + self.height)
```

---

## 🎯 Complete Game Example: Pong

```python
class PongGame:
    def __init__(self, root):
        self.canvas = tk.Canvas(root, width=800, height=600, bg='black')
        self.canvas.pack()
        
        # Paddles
        self.left_paddle = self.canvas.create_rectangle(
            20, 250, 30, 350, fill='white'
        )
        self.right_paddle = self.canvas.create_rectangle(
            770, 250, 780, 350, fill='white'
        )
        
        # Ball
        self.ball = self.canvas.create_oval(
            390, 290, 410, 310, fill='white'
        )
        self.ball_dx = 3
        self.ball_dy = 3
        
        # Scores
        self.left_score = 0
        self.right_score = 0
        
        # Controls
        self.canvas.bind_all('<w>', lambda e: self.move_paddle(self.left_paddle, -20))
        self.canvas.bind_all('<s>', lambda e: self.move_paddle(self.left_paddle, 20))
        self.canvas.bind_all('<Up>', lambda e: self.move_paddle(self.right_paddle, -20))
        self.canvas.bind_all('<Down>', lambda e: self.move_paddle(self.right_paddle, 20))
        
        self.game_loop()
    
    def game_loop(self):
        self.move_ball()
        self.check_collisions()
        self.canvas.after(16, self.game_loop)
```

---

## 🎲 Common Game Patterns

### 1. Moving Platforms
```python
class Platform:
    def __init__(self, canvas, x, y):
        self.id = canvas.create_rectangle(x, y, x+100, y+20, fill='brown')
        self.dx = 2
    
    def move(self):
        x1, y1, x2, y2 = canvas.coords(self.id)
        if x2 >= 800 or x1 <= 0:
            self.dx *= -1
        canvas.move(self.id, self.dx, 0)
```

### 2. Gravity
```python
class Player:
    def __init__(self):
        self.gravity = 0.5
        self.jump_power = -12
        self.velocity_y = 0
    
    def update(self):
        self.velocity_y += self.gravity
        self.y += self.velocity_y
    
    def jump(self):
        self.velocity_y = self.jump_power
```

### 3. Enemy AI
```python
class Enemy:
    def follow_player(self, player_x):
        if self.x < player_x:
            self.x += 2
        elif self.x > player_x:
            self.x -= 2
```

---

## 📝 Best Practices

1. **Keep FPS Consistent** - Use fixed time steps
2. **Separate Logic from Rendering** - Update then draw
3. **Use Delta Time** - For frame-independent movement
4. **Limit Scope** - Start simple, add features gradually
5. **Test Frequently** - Play your game often

---

## 🚀 Game Ideas

1. **Snake Game** - Classic snake with growing tail
2. **Breakout** - Paddle and bricks
3. **Space Invaders** - Shoot descending enemies
4. **Flappy Bird** - Navigate through obstacles
5. **Maze Runner** - Navigate a maze

---

**Files in this lesson**:
- `01_animations.py` - Smooth animations and movement
- `02_collision_detection.py` - Various collision methods
- `03_simple_game.py` - Complete breakout game
- `04_exercise.py` - Build your own snake game
