
import turtle
import math
import random

def draw_physics_rose():
    screen = turtle.Screen()
    screen.bgcolor('black')
    screen.setup(1000, 800)
    screen.tracer(0)
    
    class Petal:
        def __init__(self, x, y, size, color, angle):
            self.x = x
            self.y = y
            self.size = size
            self.color = color
            self.angle = angle
            self.velocity_x = random.uniform(-0.5, 0.5)
            self.velocity_y = random.uniform(-0.5, 0.5)
            self.angular_velocity = random.uniform(-2, 2)
            self.gravity = -0.02
            self.bounce_damping = 0.8
            self.ground_level = -300
            
        def update(self):
            """Update petal physics"""
            # Apply gravity
            self.velocity_y += self.gravity
            
            # Update position
            self.x += self.velocity_x
            self.y += self.velocity_y
            self.angle += self.angular_velocity
            
            # Bounce off ground
            if self.y < self.ground_level:
                self.y = self.ground_level
                self.velocity_y *= -self.bounce_damping
                self.velocity_x *= self.bounce_damping
                self.angular_velocity *= self.bounce_damping
            
            # Bounce off walls
            if self.x < -500 or self.x > 500:
                self.velocity_x *= -self.bounce_damping
        
        def draw(self, turtle_obj):
            """Draw the petal"""
            turtle_obj.penup()
            turtle_obj.goto(self.x, self.y)
            turtle_obj.setheading(self.angle)
            turtle_obj.pendown()
            turtle_obj.color(self.color)
            turtle_obj.begin_fill()
            turtle_obj.circle(self.size, 60)
            turtle_obj.left(120)
            turtle_obj.circle(self.size, 60)
            turtle_obj.end_fill()
            turtle_obj.left(120)
    
    class Wind:
        def __init__(self):
            self.strength = 0
            self.direction = 0
            self.change_timer = 0
        
        def update(self):
            """Update wind parameters"""
            self.change_timer += 1
            if self.change_timer > 60:  # Change wind every 60 frames
                self.strength = random.uniform(0, 0.3)
                self.direction = random.uniform(0, 360)
                self.change_timer = 0
        
        def apply_to_petal(self, petal):
            """Apply wind force to petal"""
            wind_x = self.strength * math.cos(math.radians(self.direction))
            wind_y = self.strength * math.sin(math.radians(self.direction))
            
            petal.velocity_x += wind_x
            petal.velocity_y += wind_y
    
    def create_initial_rose():
        """Create the initial rose structure"""
        rose_turtle = turtle.Turtle()
        rose_turtle.speed(0)
        rose_turtle.hideturtle()
        
        # Draw stem
        rose_turtle.penup()
        rose_turtle.goto(0, -50)
        rose_turtle.pendown()
        rose_turtle.color('green')
        rose_turtle.pensize(8)
        rose_turtle.setheading(270)
        rose_turtle.forward(200)
        
        # Draw leaves
        rose_turtle.penup()
        rose_turtle.goto(-15, -150)
        rose_turtle.pendown()
        rose_turtle.color('darkgreen')
        rose_turtle.begin_fill()
        rose_turtle.setheading(225)
        rose_turtle.circle(20, 90)
        rose_turtle.circle(10, 90)
        rose_turtle.end_fill()
        
        rose_turtle.penup()
        rose_turtle.goto(15, -180)
        rose_turtle.pendown()
        rose_turtle.begin_fill()
        rose_turtle.setheading(315)
        rose_turtle.circle(-20, 90)
        rose_turtle.circle(-10, 90)
        rose_turtle.end_fill()
    
    def create_falling_petals():
        """Create petals that will fall with physics"""
        petals = []
        colors = ['red', 'pink', 'lightcoral', 'mistyrose']
        
        # Create petals in rose formation initially
        for layer in range(4):
            petal_count = 8 - layer * 2
            radius = layer * 15
            size = 25 - layer * 5
            
            for i in range(petal_count):
                angle = (360 / petal_count) * i + layer * 22.5
                x = radius * math.cos(math.radians(angle))
                y = radius * math.sin(math.radians(angle)) + 50
                
                petal = Petal(x, y, size, colors[layer], angle)
                petals.append(petal)
        
        return petals
    
    # Initialize simulation
    petals = create_falling_petals()
    wind = Wind()
    physics_turtle = turtle.Turtle()
    physics_turtle.speed(0)
    physics_turtle.hideturtle()
    
    frame_count = 0
    
    # Animation loop
    while frame_count < 1000:  # Run for 1000 frames
        screen.clear()
        screen.bgcolor('black')
        
        # Draw static elements
        create_initial_rose()
        
        # Update wind
        wind.update()
        
        # Update and draw petals
        for petal in petals:
            wind.apply_to_petal(petal)
            petal.update()
            petal.draw(physics_turtle)
        
        # Add wind indicator
        wind_indicator = turtle.Turtle()
        wind_indicator.hideturtle()
        wind_indicator.penup()
        wind_indicator.goto(-480, 350)
        wind_indicator.color('white')
        wind_indicator.write(f'Wind: {wind.strength:.2f}', font=('Arial', 12, 'normal'))
        
        # Add frame counter
        wind_indicator.goto(-480, 320)
        wind_indicator.write(f'Frame: {frame_count}', font=('Arial', 12, 'normal'))
        
        screen.update()
        frame_count += 1
    
    screen.exitonclick()

draw_physics_rose()

