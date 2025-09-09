import turtle
import math

class InteractiveRoseBuilder:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.bgcolor('black')
        self.screen.setup(1200, 800)
        self.screen.title('Interactive Rose Builder')
        
        self.current_color = 'red'
        self.current_size = 30
        self.petal_count = 8
        self.rose_parts = []
        
        self.setup_ui()
        self.setup_controls()
    
    def setup_ui(self):
        """Set up user interface elements"""
        self.ui_turtle = turtle.Turtle()
        self.ui_turtle.hideturtle()
        self.ui_turtle.speed(0)
        
        # Draw control panel
        self.draw_control_panel()
        
        # Draw color palette
        self.draw_color_palette()
        
        # Draw size controls
        self.draw_size_controls()
    
    def draw_control_panel(self):
        """Draw the control panel"""
        self.ui_turtle.penup()
        self.ui_turtle.goto(-580, 350)
        self.ui_turtle.pendown()
        self.ui_turtle.color('white')
        self.ui_turtle.pensize(2)
        
        # Draw panel border
        for _ in range(2):
            self.ui_turtle.forward(200)
            self.ui_turtle.right(90)
            self.ui_turtle.forward(400)
            self.ui_turtle.right(90)
        
        # Add instructions
        self.ui_turtle.penup()
        self.ui_turtle.goto(-570, 320)
        self.ui_turtle.write('Rose Builder Controls:', font=('Arial', 14, 'bold'))
        
        instructions = [
            'Click to place petals',
            'Press C to change color',
            'Press + to increase size',
            'Press - to decrease size',
            'Press S to save rose',
            'Press R to reset',
            'Press SPACE for auto-rose'
        ]
        
        for i, instruction in enumerate(instructions):
            self.ui_turtle.goto(-570, 290 - i * 25)
            self.ui_turtle.write(instruction, font=('Arial', 10, 'normal'))
    
    def draw_color_palette(self):
        """Draw color selection palette"""
        colors = ['red', 'pink', 'white', 'yellow', 'purple', 'orange']
        
        self.ui_turtle.penup()
        self.ui_turtle.goto(-570, 50)
        self.ui_turtle.write('Colors:', font=('Arial', 12, 'bold'))
        
        for i, color in enumerate(colors):
            x = -570 + (i % 3) * 60
            y = 20 - (i // 3) * 40
            
            self.ui_turtle.penup()
            self.ui_turtle.goto(x, y)
            self.ui_turtle.pendown()
            self.ui_turtle.color(color)
            self.ui_turtle.begin_fill()
            self.ui_turtle.circle(15)
            self.ui_turtle.end_fill()
    
    def draw_size_controls(self):
        """Draw size control indicators"""
        self.ui_turtle.penup()
        self.ui_turtle.goto(-570, -80)
        self.ui_turtle.color('white')
        self.ui_turtle.write('Size Controls:', font=('Arial', 12, 'bold'))
        
        # Draw size examples
        sizes = [10, 20, 30, 40]
        for i, size in enumerate(sizes):
            x = -570 + i * 50
            y = -120
            
            self.ui_turtle.penup()
            self.ui_turtle.goto(x, y)
            self.ui_turtle.pendown()
            self.ui_turtle.color('lightblue')
            self.ui_turtle.begin_fill()
            self.ui_turtle.circle(size // 2)
            self.ui_turtle.end_fill()
    
    def setup_controls(self):
        """Set up keyboard and mouse controls"""
        self.screen.listen()
        self.screen.onclick(self.place_petal)
        self.screen.onkey(self.change_color, 'c')
        self.screen.onkey(self.increase_size, 'plus')
        self.screen.onkey(self.decrease_size, 'minus')
        self.screen.onkey(self.save_rose, 's')
        self.screen.onkey(self.reset_canvas, 'r')
        self.screen.onkey(self.create_auto_rose, 'space')
    
    def place_petal(self, x, y):
        """Place a petal at clicked position"""
        if x < -400:  # Don't place petals in control area
            return
        
        petal_turtle = turtle.Turtle()
        petal_turtle.speed(0)
        petal_turtle.hideturtle()
        petal_turtle.penup()
        petal_turtle.goto(x, y)
        petal_turtle.pendown()
        petal_turtle.color(self.current_color)
        petal_turtle.begin_fill()
        
        # Draw petal
        petal_turtle.circle(self.current_size, 60)
        petal_turtle.left(120)
        petal_turtle.circle(self.current_size, 60)
        petal_turtle.end_fill()
        
        # Store petal info
        self.rose_parts.append({
            'type': 'petal',
            'x': x, 'y': y,
            'size': self.current_size,
            'color': self.current_color
        })
        
        self.update_status()
    
    def change_color(self):
        """Cycle through available colors"""
        colors = ['red', 'pink', 'white', 'yellow', 'purple', 'orange']
        current_index = colors.index(self.current_color)
        self.current_color = colors[(current_index + 1) % len(colors)]
        self.update_status()
    
    def increase_size(self):
        """Increase petal size"""
        self.current_size = min(50, self.current_size + 5)
        self.update_status()
    
    def decrease_size(self):
        """Decrease petal size"""
        self.current_size = max(10, self.current_size - 5)
        self.update_status()
    
    def update_status(self):
        """Update status display"""
        status_turtle = turtle.Turtle()
        status_turtle.hideturtle()
        status_turtle.speed(0)
        
        # Clear previous status
        status_turtle.penup()
        status_turtle.goto(-570, -200)
        status_turtle.pendown()
        status_turtle.color('black')
        status_turtle.begin_fill()
        for _ in range(4):
            status_turtle.forward(180)
            status_turtle.right(90)
        status_turtle.end_fill()
        
        # Write new status
        status_turtle.penup()
        status_turtle.goto(-570, -180)
        status_turtle.color('white')
        status_turtle.write(f'Color: {self.current_color}', font=('Arial', 10, 'normal'))
        status_turtle.goto(-570, -200)
        status_turtle.write(f'Size: {self.current_size}', font=('Arial', 10, 'normal'))
        status_turtle.goto(-570, -220)
        status_turtle.write(f'Petals: {len(self.rose_parts)}', font=('Arial', 10, 'normal'))
    
    def create_auto_rose(self):
        """Create an automatic rose design"""
        center_x, center_y = 0, 0
        
        # Create layered rose
        layers = [
            {'count': 12, 'radius': 80, 'size': 35, 'color': 'red'},
            {'count': 8, 'radius': 50, 'size': 25, 'color': 'pink'},
            {'count': 6, 'radius': 25, 'size': 20, 'color': 'white'},
        ]
        
        for layer in layers:
            angle_step = 360 / layer['count']
            for i in range(layer['count']):
                angle = i * angle_step
                x = center_x + layer['radius'] * math.cos(math.radians(angle))
                y = center_y + layer['radius'] * math.sin(math.radians(angle))
                
                # Temporarily set current settings
                old_color = self.current_color
                old_size = self.current_size
                
                self.current_color = layer['color']
                self.current_size = layer['size']
                
                self.place_petal(x, y)
                
                # Restore settings
                self.current_color = old_color
                self.current_size = old_size
        
        # Add stem
        self.draw_stem(center_x, center_y - 100)
    
    def draw_stem(self, x, y):
        """Draw stem for the rose"""
        stem_turtle = turtle.Turtle()
        stem_turtle.speed(0)
        stem_turtle.hideturtle()
        stem_turtle.penup()
        stem_turtle.goto(x, y)
        stem_turtle.pendown()
        stem_turtle.color('green')
        stem_turtle.pensize(8)
        stem_turtle.setheading(270)
        stem_turtle.forward(150)
        
        # Add leaves
        stem_turtle.penup()
        stem_turtle.goto(x - 20, y - 50)
        stem_turtle.pendown()
        stem_turtle.color('darkgreen')
        stem_turtle.begin_fill()
        stem_turtle.setheading(225)
        stem_turtle.circle(15, 90)
        stem_turtle.circle(8, 90)
        stem_turtle.end_fill()
    
    def save_rose(self):
        """Save the current rose design"""
        save_turtle = turtle.Turtle()
        save_turtle.hideturtle()
        save_turtle.penup()
        save_turtle.goto(0, 350)
        save_turtle.color('yellow')
        save_turtle.write('Rose Saved!', align='center', font=('Arial', 16, 'bold'))
        
        # Here you could add actual file saving functionality
        print(f"Rose saved with {len(self.rose_parts)} parts")
    
    def reset_canvas(self):
        """Reset the canvas"""
        # Clear drawing area only
        clear_turtle = turtle.Turtle()
        clear_turtle.speed(0)
        clear_turtle.hideturtle()
        clear_turtle.penup()
        clear_turtle.goto(-400, 400)
        clear_turtle.pendown()
        clear_turtle.color('black')
        clear_turtle.begin_fill()
        for _ in range(4):
            clear_turtle.forward(800)
            clear_turtle.right(90)
        clear_turtle.end_fill()
        
        self.rose_parts = []
        self.update_status()
    
    def run(self):
        """Start the interactive rose builder"""
        self.update_status()
        self.screen.exitonclick()

# Create and run the interactive rose builder
builder = InteractiveRoseBuilder()
builder.run()
