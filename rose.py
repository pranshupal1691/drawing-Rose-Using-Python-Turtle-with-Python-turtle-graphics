
# is file main 4 type ke rose making logic include hai one by one run honge 
#jo apko run karna hai un comment karo baki tino ki comment kar dena hoga 




import turtle
import math

def draw_simple_rose():
    # Set up the screen
    screen = turtle.Screen()
    screen.bgcolor("black")
    screen.title("Rose Drawing")
    
    # Create turtle
    rose = turtle.Turtle()
    rose.speed(10)
    rose.color("red")
    
    # Draw rose petals
    for i in range(36):
        rose.circle(100)
        rose.right(10)
    
    # Draw stem
    rose.penup()
    rose.goto(0, -100)
    rose.pendown()
    rose.color("green")
    rose.width(5)
    rose.setheading(270)
    rose.forward(200)
    
    # Draw leaves
    rose.penup()
    rose.goto(-20, -150)
    rose.pendown()
    rose.color("green")
    rose.width(3)
    rose.setheading(225)
    rose.circle(30, 90)
    
    rose.penup()
    rose.goto(20, -180)
    rose.pendown()
    rose.setheading(315)
    rose.circle(30, 90)
    
    screen.exitonclick()

# Run the function
draw_simple_rose()



import turtle
import math

def draw_mathematical_rose():
    screen = turtle.Screen()
    screen.bgcolor("black")
    screen.setup(800, 600)
    
    rose = turtle.Turtle()
    rose.speed(0)
    rose.color("pink")
    rose.pensize(2)
    
    # Mathematical rose using polar coordinates
    # r = a * cos(k * θ)
    a = 100
    k = 7  # Number of petals (if odd) or 2*k petals (if even)
    
    rose.penup()
    
    for angle in range(0, 360 * k, 1):
        theta = math.radians(angle)
        r = a * math.cos(k * theta)
        
        x = r * math.cos(theta)
        y = r * math.sin(theta)
        
        rose.goto(x, y)
        if angle == 0:
            rose.pendown()
    
    # Add stem
    rose.penup()
    rose.goto(0, -50)
    rose.pendown()
    rose.color("green")
    rose.pensize(5)
    rose.setheading(270)
    rose.forward(150)
    
    screen.exitonclick()

draw_mathematical_rose()


# this second type of rose making logic

import turtle
import random

def draw_detailed_rose():
    screen = turtle.Screen()
    screen.bgcolor("black")
    screen.setup(800, 600)
    
    rose = turtle.Turtle()
    rose.speed(0)
    
    def draw_petal(radius, color):
        rose.color(color)
        rose.begin_fill()
        rose.circle(radius, 60)
        rose.left(120)
        rose.circle(radius, 60)
        rose.end_fill()
        rose.left(120)
    
    # Draw multiple layers of petals
    colors = ["darkred", "red", "lightcoral", "pink"]
    sizes = [80, 60, 40, 20]
    
    for i in range(4):
        rose.penup()
        rose.goto(0, 0)
        rose.pendown()
        
        petals = 8 - i * 2
        angle = 360 / petals
        
        for j in range(petals):
            draw_petal(sizes[i], colors[i])
            rose.right(angle)
    
    # Draw center
    rose.penup()
    rose.goto(0, -10)
    rose.pendown()
    rose.color("yellow")
    rose.begin_fill()
    rose.circle(10)
    rose.end_fill()
    
    # Draw stem
    rose.penup()
    rose.goto(0, -80)
    rose.pendown()
    rose.color("green")
    rose.pensize(8)
    rose.setheading(270)
    rose.forward(200)
    
    # Draw thorns
    rose.pensize(3)
    for i in range(5):
        y_pos = -100 - i * 30
        rose.penup()
        rose.goto(-4, y_pos)
        rose.pendown()
        rose.setheading(225)
        rose.forward(15)
        rose.backward(15)
        
        rose.penup()
        rose.goto(4, y_pos - 15)
        rose.pendown()
        rose.setheading(315)
        rose.forward(15)
        rose.backward(15)
    
    # Draw leaves
    def draw_leaf(x, y, heading):
        rose.penup()
        rose.goto(x, y)
        rose.pendown()
        rose.color("darkgreen")
        rose.pensize(2)
        rose.setheading(heading)
        rose.begin_fill()
        rose.circle(25, 90)
        rose.left(90)
        rose.circle(25, 90)
        rose.end_fill()
    
    draw_leaf(-15, -200, 135)
    draw_leaf(15, -230, 45)
    
    rose.hideturtle()
    screen.exitonclick()

draw_detailed_rose()




#thord type of rose making logic



import turtle
import math

def draw_parametric_rose():
    screen = turtle.Screen()
    screen.bgcolor('black')
    screen.setup(1000, 800)
    
    rose = turtle.Turtle()
    rose.speed(0)
    rose.hideturtle()
    
    def parametric_rose_equation(t, a=100, n=5):
        """
        Parametric equations for rose curve
        x = a * cos(n*t) * cos(t)
        y = a * cos(n*t) * sin(t)
        """
        r = a * math.cos(n * t)
        x = r * math.cos(t)
        y = r * math.sin(t)
        return x, y
    
    def draw_parametric_curve(equation_func, color, width=2, steps=1000):
        rose.color(color)
        rose.pensize(width)
        rose.penup()
        
        first_point = True
        for i in range(steps + 1):
            t = 2 * math.pi * i / steps * 5  # 5 complete rotations
            x, y = equation_func(t)
            
            rose.goto(x, y)
            if first_point:
                rose.pendown()
                first_point = False
    
    # Draw multiple roses with different parameters
    colors = ['red', 'pink', 'lightcoral', 'mistyrose']
    sizes = [80, 60, 40, 20]
    
    for i, (color, size) in enumerate(zip(colors, sizes)):
        draw_parametric_curve(
            lambda t: parametric_rose_equation(t, size, 5),
            color,
            width=3-i//2
        )
    
    # Add decorative elements
    add_decorative_elements()
    
    screen.exitonclick()

def add_decorative_elements():
    """Add decorative elements around the rose"""
    decorator = turtle.Turtle()
    decorator.speed(0)
    decorator.hideturtle()
    
    # Add sparkles around the rose
    sparkle_positions = [
        (120, 80), (-100, 90), (110, -70), (-90, -80),
        (150, 20), (-130, 30), (80, 120), (-70, -120)
    ]
    
    for x, y in sparkle_positions:
        draw_sparkle(decorator, x, y)
    
    # Add title
    decorator.penup()
    decorator.goto(-100, 200)
    decorator.color('white')
    decorator.write('Parametric Rose', font=('Arial', 16, 'bold'))

def draw_sparkle(turtle_obj, x, y):
    """Draw a small sparkle at given position"""
    turtle_obj.penup()
    turtle_obj.goto(x, y)
    turtle_obj.pendown()
    turtle_obj.color('gold')
    turtle_obj.pensize(2)
    
    # Draw sparkle as intersecting lines
    for angle in [0, 45, 90, 135]:
        turtle_obj.setheading(angle)
        turtle_obj.forward(8)
        turtle_obj.backward(16)
        turtle_obj.forward(8)

draw_parametric_rose()



# fourt type rose making logic 


import turtle
import time
import math

def animated_blooming_rose():
    screen = turtle.Screen()
    screen.bgcolor('black')
    screen.setup(800, 600)
    screen.tracer(0)
    
    rose = turtle.Turtle()
    rose.hideturtle()
    rose.speed(0)
    
    def draw_growing_stem(growth_stage):
        """Draw stem that grows over time"""
        rose.penup()
        rose.goto(0, -50)
        rose.pendown()
        rose.color('green')
        rose.pensize(6)
        rose.setheading(270)
        stem_length = 150 * growth_stage
        rose.forward(stem_length)
        
        # Add leaves when stem is grown enough
        if growth_stage > 0.6:
            leaf_alpha = (growth_stage - 0.6) / 0.4
            draw_animated_leaves(leaf_alpha)
    
    def draw_animated_leaves(alpha):
        """Draw leaves with growth animation"""
        rose.color('darkgreen')
        rose.pensize(3)
        
        # Left leaf
        rose.penup()
        rose.goto(-10, -120)
        rose.pendown()
        rose.setheading(225)
        rose.begin_fill()
        rose.circle(20 * alpha, 90)
        rose.circle(10 * alpha, 90)
        rose.end_fill()
        
        # Right leaf
        rose.penup()
        rose.goto(10, -150)
        rose.pendown()
        rose.setheading(315)
        rose.begin_fill()
        rose.circle(-20 * alpha, 90)
        rose.circle(-10 * alpha, 90)
        rose.end_fill()
    
    def draw_blooming_petals(bloom_stage):
        """Draw petals that bloom gradually"""
        if bloom_stage <= 0:
            return
        
        colors = ['darkred', 'red', 'lightcoral', 'pink']
        sizes = [40, 30, 20, 10]
        petal_counts = [8, 6, 4, 2]
        
        for layer in range(4):
            if bloom_stage > layer * 0.25:
                layer_progress = min(1.0, (bloom_stage - layer * 0.25) / 0.25)
                draw_petal_layer(colors[layer], sizes[layer] * layer_progress, 
                               petal_counts[layer], layer * 45)
    
    def draw_petal_layer(color, size, count, rotation):
        """Draw a single layer of petals"""
        rose.color(color)
        angle_step = 360 / count
        
        for i in range(count):
            rose.penup()
            rose.goto(0, 0)
            rose.setheading(i * angle_step + rotation)
            rose.pendown()
            rose.begin_fill()
            rose.circle(size, 60)
            rose.left(120)
            rose.circle(size, 60)
            rose.end_fill()
            rose.left(120)
    
    # Animation loop
    total_frames = 200
    
    for frame in range(total_frames + 1):
        screen.clear()
        screen.bgcolor('black')
        
        # Calculate animation progress
        progress = frame / total_frames
        
        # Stem grows first (0-40% of animation)
        stem_progress = min(1.0, progress / 0.4)
        draw_growing_stem(stem_progress)
        
        # Petals bloom after stem is grown (40-100% of animation)
        if progress > 0.4:
            bloom_progress = (progress - 0.4) / 0.6
            draw_blooming_petals(bloom_progress)
        
        # Add sparkle effect when fully bloomed
        if progress > 0.9:
            add_sparkle_effect(frame)
        
        # Add title
        rose.penup()
        rose.goto(-100, 250)
        rose.color('white')
        rose.write('Blooming Rose Animation', font=('Arial', 16, 'bold'))
        
        screen.update()
        time.sleep(0.05)
    
    screen.exitonclick()

def add_sparkle_effect(frame):
    """Add twinkling sparkles around the bloomed rose"""
    sparkle = turtle.Turtle()
    sparkle.hideturtle()
    sparkle.speed(0)
    
    # Create twinkling effect
    sparkle_positions = [
        (60, 40), (-50, 45), (55, -30), (-45, -35),
        (80, 10), (-70, 15), (40, 70), (-35, -60)
    ]
    
    for i, (x, y) in enumerate(sparkle_positions):
        if (frame + i * 10) % 30 < 15:  # Twinkling effect
            sparkle.penup()
            sparkle.goto(x, y)
            sparkle.pendown()
            sparkle.color('gold')
            sparkle.pensize(3)
            
            # Draw star sparkle
            for _ in range(4):
                sparkle.forward(8)
                sparkle.backward(8)
                sparkle.right(45)

animated_blooming_rose()





