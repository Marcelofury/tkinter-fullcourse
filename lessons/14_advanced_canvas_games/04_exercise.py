"""
Lesson 14.4: Exercise - Build Your Own Snake Game
Complete snake game implementation with food and collision detection
"""

import tkinter as tk
import random

class SnakeGame:
    def __init__(self, root):
        self.root = root
        root.title("Snake Game - Use Arrow Keys")
        root.geometry("620x680")
        root.resizable(False, False)
        root.config(bg='#2c3e50')
        
        # Game constants
        self.GRID_SIZE = 20  # Size of each grid cell
        self.GRID_WIDTH = 30
        self.GRID_HEIGHT = 30
        self.WIDTH = self.GRID_SIZE * self.GRID_WIDTH
        self.HEIGHT = self.GRID_SIZE * self.GRID_HEIGHT
        
        # Canvas
        self.canvas = tk.Canvas(root, width=self.WIDTH, height=self.HEIGHT, 
                               bg='#1a1a1a', highlightthickness=0)
        self.canvas.pack(pady=10)
        
        # Game state
        self.state = 'MENU'  # MENU, PLAYING, GAME_OVER
        self.score = 0
        self.high_score = 0
        self.speed = 100  # Initial speed (ms per move)
        
        # Snake
        self.snake = [(15, 15), (14, 15), (13, 15)]  # Head is first element
        self.direction = 'Right'
        self.next_direction = 'Right'
        
        # Food
        self.food = None
        self.spawn_food()
        
        # Snake segments on canvas
        self.snake_segments = []
        self.food_item = None
        
        # UI
        self.score_label = tk.Label(root, text=f"Score: {self.score}  |  High Score: {self.high_score}",
                                   font=('Arial', 14, 'bold'), bg='#2c3e50', fg='white')
        self.score_label.pack(pady=5)
        
        # Menu/Game Over text
        self.menu_text = self.canvas.create_text(
            self.WIDTH // 2, self.HEIGHT // 2,
            text="SNAKE GAME\n\nPress SPACE to Start\n\nUse Arrow Keys to Move\n\nEat food to grow!",
            fill='#3498db', font=('Arial', 18, 'bold'), justify='center'
        )
        
        # Controls
        btn_frame = tk.Frame(root, bg='#2c3e50')
        btn_frame.pack(pady=5)
        
        tk.Button(btn_frame, text="New Game", command=self.new_game,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                 width=12, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Quit", command=root.quit,
                 bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'),
                 width=12, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        # Key bindings
        root.bind('<Up>', lambda e: self.change_direction('Up'))
        root.bind('<Down>', lambda e: self.change_direction('Down'))
        root.bind('<Left>', lambda e: self.change_direction('Left'))
        root.bind('<Right>', lambda e: self.change_direction('Right'))
        root.bind('<space>', lambda e: self.start_game())
        root.bind('w', lambda e: self.change_direction('Up'))
        root.bind('s', lambda e: self.change_direction('Down'))
        root.bind('a', lambda e: self.change_direction('Left'))
        root.bind('d', lambda e: self.change_direction('Right'))
        
        # Draw grid
        self.draw_grid()
        
        # Start game loop
        self.game_loop()
    
    def draw_grid(self):
        """Draw grid lines"""
        for i in range(0, self.WIDTH, self.GRID_SIZE):
            self.canvas.create_line(i, 0, i, self.HEIGHT, fill='#2a2a2a')
        for i in range(0, self.HEIGHT, self.GRID_SIZE):
            self.canvas.create_line(0, i, self.WIDTH, i, fill='#2a2a2a')
    
    def spawn_food(self):
        """Spawn food at random location not occupied by snake"""
        while True:
            x = random.randint(0, self.GRID_WIDTH - 1)
            y = random.randint(0, self.GRID_HEIGHT - 1)
            
            if (x, y) not in self.snake:
                self.food = (x, y)
                break
    
    def change_direction(self, new_direction):
        """Change snake direction (prevent 180-degree turns)"""
        if self.state != 'PLAYING':
            return
        
        # Prevent reversing direction
        opposites = {'Up': 'Down', 'Down': 'Up', 'Left': 'Right', 'Right': 'Left'}
        if new_direction != opposites.get(self.direction):
            self.next_direction = new_direction
    
    def start_game(self):
        """Start new game"""
        if self.state in ('MENU', 'GAME_OVER'):
            self.new_game()
    
    def new_game(self):
        """Reset game to initial state"""
        self.state = 'PLAYING'
        self.score = 0
        self.speed = 100
        self.snake = [(15, 15), (14, 15), (13, 15)]
        self.direction = 'Right'
        self.next_direction = 'Right'
        self.spawn_food()
        
        # Hide menu
        self.canvas.itemconfig(self.menu_text, state='hidden')
        
        # Update UI
        self.update_score()
    
    def update_score(self):
        """Update score display"""
        self.score_label.config(text=f"Score: {self.score}  |  High Score: {self.high_score}")
    
    def game_loop(self):
        """Main game loop"""
        if self.state == 'PLAYING':
            # Update direction
            self.direction = self.next_direction
            
            # Get current head position
            head_x, head_y = self.snake[0]
            
            # Calculate new head position
            if self.direction == 'Up':
                new_head = (head_x, head_y - 1)
            elif self.direction == 'Down':
                new_head = (head_x, head_y + 1)
            elif self.direction == 'Left':
                new_head = (head_x - 1, head_y)
            else:  # Right
                new_head = (head_x + 1, head_y)
            
            # Check wall collision
            if (new_head[0] < 0 or new_head[0] >= self.GRID_WIDTH or
                new_head[1] < 0 or new_head[1] >= self.GRID_HEIGHT):
                self.game_over()
                return
            
            # Check self collision
            if new_head in self.snake:
                self.game_over()
                return
            
            # Add new head
            self.snake.insert(0, new_head)
            
            # Check food collision
            if new_head == self.food:
                # Eat food - don't remove tail (snake grows)
                self.score += 10
                self.update_score()
                
                # Increase speed slightly
                if self.speed > 50:
                    self.speed -= 2
                
                # Spawn new food
                self.spawn_food()
            else:
                # No food - remove tail (snake moves)
                self.snake.pop()
            
            # Draw everything
            self.draw_game()
            
            # Schedule next update
            self.root.after(self.speed, self.game_loop)
        else:
            # Still need to schedule for when game restarts
            self.root.after(100, self.game_loop)
    
    def draw_game(self):
        """Draw snake and food"""
        # Clear old snake
        for segment in self.snake_segments:
            self.canvas.delete(segment)
        self.snake_segments = []
        
        # Draw snake
        for i, (x, y) in enumerate(self.snake):
            px = x * self.GRID_SIZE
            py = y * self.GRID_SIZE
            
            # Head is different color
            if i == 0:
                color = '#2ecc71'  # Bright green head
                outline = '#27ae60'
            else:
                color = '#16a085'  # Teal body
                outline = '#138d75'
            
            segment = self.canvas.create_rectangle(
                px + 1, py + 1,
                px + self.GRID_SIZE - 1, py + self.GRID_SIZE - 1,
                fill=color, outline=outline, width=2
            )
            self.snake_segments.append(segment)
        
        # Delete old food
        if self.food_item:
            self.canvas.delete(self.food_item)
        
        # Draw food
        fx = self.food[0] * self.GRID_SIZE
        fy = self.food[1] * self.GRID_SIZE
        self.food_item = self.canvas.create_oval(
            fx + 3, fy + 3,
            fx + self.GRID_SIZE - 3, fy + self.GRID_SIZE - 3,
            fill='#e74c3c', outline='#c0392b', width=2
        )
    
    def game_over(self):
        """Handle game over"""
        self.state = 'GAME_OVER'
        
        # Update high score
        if self.score > self.high_score:
            self.high_score = self.score
            self.update_score()
        
        # Show game over message
        self.canvas.itemconfig(self.menu_text, state='normal',
            text=f"GAME OVER!\n\nFinal Score: {self.score}\nHigh Score: {self.high_score}\n\nPress SPACE to Restart")

def main():
    root = tk.Tk()
    game = SnakeGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
