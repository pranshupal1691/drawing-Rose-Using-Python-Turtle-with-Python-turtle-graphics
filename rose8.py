
import turtle
import random
import math

def draw_rose_bouquet():
    screen = turtle.Screen()
    screen.bgcolor('lightblue')
    screen.setup(1000, 800)
    
    # Rose positions and characteristics for bouquet
    roses_data = [
        {'x': 0, 'y': 50, 'color': 'red', 'size': 35, 'rotation': 0},
        {'x': -60, 'y': 20, 'color': 'pink', 'size': 30, 'rotation': 30},
        {'x': 60, 'y': 25, 'color': 'white', 'size': 32, 'rotation': -20},
        {'x': -30, 'y': -10, 'color': 'yellow', 'size': 28, 'rotation': 45},
        {'x': 30, 'y': -5, 'color': 'purple', 'size': 29, 'rotation': -45},
        {'x': -90, 'y': -40, 'color': 'red', 'size': 25, 'rotation': 60},
        {'x': 90, 'y': -35, 'color': 'pink', 'size': 27, 'rotation': -60}
    ]
    
    def draw_bouquet_rose(data):
        """Draw a single rose for the bouquet"""
        rose = turtle.Turtle()
        rose.speed(0)
        rose.hideturtle()
        
        x, y = data['x'], data['y']
        color = data['color']
        size = data['size']
        rotation = data['rotation']
        
        # Draw stem
        rose.penup()
        rose.goto(x, y - size)
        rose.pendown()
        rose.color('green')
        rose.pensize(4)
        rose.setheading(270 + rotation * 0.3)
        rose.forward(80)
        
        # Draw rose head
        rose.penup()
        rose.goto(x, y)
        rose.pendown()
        
        # Get color variations
        colors = get_color_variations(color)
        
        # Draw multiple petal layers
        for layer in range(3):
            rose.color(colors[layer])
            layer_size = size - layer * 8
            petal_count = 8 - layer * 2
            angle_step = 360 / petal_count
            
            for i in range(petal_count):
                rose.penup()
                rose.goto(x, y)
                rose.setheading(i * angle_step + rotation + layer * 22.5)
                rose.pendown()
                rose.begin_fill()
                rose.circle(layer_size, 60)
                rose.left(120)
                rose.circle(layer_size, 60)
                rose.end_fill()
                rose.left(120)
        
        # Center
        rose.penup()
        rose.goto(x, y - 4)
        rose.pendown()
        rose.color('gold')
        rose.begin_fill()
        rose.circle(4)
        rose.end_fill()
    
    def get_color_variations(base_color):
        """Get color variations for layered petals"""
        color_map = {
            'red': ['darkred', 'red', 'lightcoral'],
            'pink': ['deeppink', 'hotpink', 'lightpink'],
            'white': ['gray', 'lightgray', 'white'],
            'yellow': ['orange', 'gold', 'lightyellow'],
            'purple': ['indigo', 'purple', 'plum']
        }
        return color_map.get(base_color, ['red', 'pink', 'white'])
    
    def draw_bouquet_wrapper():
        """Draw decorative wrapper around the bouquet"""
        wrapper = turtle.Turtle()
        wrapper.speed(0)
        wrapper.hideturtle()
        
        # Draw wrapper paper
        wrapper.penup()
        wrapper.goto(-120, -100)
        wrapper.pendown()
        wrapper.color('lightcyan')
        wrapper.begin_fill()
        
        # Create wrapper shape
        wrapper.setheading(0)
        wrapper.forward(240)
        wrapper.setheading(120)
        wrapper.forward(200)
        wrapper.setheading(180)
        wrapper.forward(80)
        wrapper.setheading(240)
        wrapper.forward(200)
        wrapper.end_fill()
        
        # Add wrapper pattern
        wrapper.color('cyan')
        wrapper.pensize(2)
        for i in range(5):
            wrapper.penup()
            wrapper.goto(-100 + i * 40, -80)
            wrapper.pendown()
            wrapper.setheading(60)
            wrapper.forward(30)
            wrapper.backward(15)
            wrapper.right(60)
            wrapper.forward(10)
            wrapper.backward(10)
            wrapper.left(120)
            wrapper.forward(10)
        
        # Draw ribbon
        draw_ribbon()
    
    def draw_ribbon():
        """Draw decorative ribbon"""
        ribbon = turtle.Turtle()
        ribbon.speed(0)
        ribbon.hideturtle()
        
        # Main ribbon
        ribbon.penup()
        ribbon.goto(-40, -120)
        ribbon.pendown()
        ribbon.color('red')
        ribbon.pensize(8)
        ribbon.setheading(0)
        ribbon.forward(80)
        
        # Ribbon bow
        ribbon.penup()
        ribbon.goto(0, -115)
        ribbon.pendown()
        ribbon.color('darkred')
        ribbon.begin_fill()
        
        # Left bow part
        ribbon.setheading(135)
        ribbon.circle(15, 180)
        ribbon.setheading(315)
        ribbon.circle(15, 180)
        
        ribbon.end_fill()
        
        # Ribbon tails
        ribbon.color('red')
        ribbon.pensize(6)
        
        # Left tail
        ribbon.penup()
        ribbon.goto(-15, -125)
        ribbon.pendown()
        ribbon.setheading(225)
        ribbon.forward(30)
        
        # Right tail
        ribbon.penup()
        ribbon.goto(15, -125)
        ribbon.pendown()
        ribbon.setheading(315)
        ribbon.forward(30)
    
    # Draw the complete bouquet
    draw_bouquet_wrapper()
    
    for rose_data in roses_data:
        draw_bouquet_rose(rose_data)
    
    # Add title and decorations
    title = turtle.Turtle()
    title.hideturtle()
    title.penup()
    title.goto(-150, 300)
    title.color('darkred')
    title.write('Beautiful Rose Bouquet', font=('Arial', 20, 'bold'))
    
    # Add floating hearts
    for i in range(8):
        x = random.randint(-400, 400)
        y = random.randint(200, 350)
        draw_heart(x, y)
    
    screen.exitonclick()

def draw_heart(x, y):
    """Draw a small decorative heart"""
    heart = turtle.Turtle()
    heart.speed(0)
    heart.hideturtle()
    heart.penup()
    heart.goto(x, y)
    heart.pendown()
    heart.color('pink')
    heart.begin_fill()
    heart.left(45)
    heart.forward(10)
    heart.circle(5, 180)
    heart.right(90)
    heart.circle(5, 180)
    heart.forward(10)
    heart.end_fill()

draw_rose_bouquet()



