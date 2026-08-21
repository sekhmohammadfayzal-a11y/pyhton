import turtle
import math
import random

# Screen configuration
screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(width=600, height=600)

# Turtle configuration
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(1)

# Color palette
colors = ["red", "blue", "lime", "yellow", "cyan", "magenta", "orange", "pink"]

# Draw loop
for i in range(120):
    angle = i * (math.pi * 2) / 120
    
    # FIXED: Corrected mathematical equations and operator spacing
    x = 16 * (math.sin(angle) ** 3) * 15
    y = (13 * math.cos(angle) - 5 * math.cos(2 * angle) - 2 * math.cos(3 * angle) - math.cos(4 * angle)) * 15
    
    # Select random neon color
    c = random.choice(colors)
    t.color(c)
    
    # Jump to the calculated heart coordinate
    t.penup()
    t.goto(x, y)
    t.pendown()
    
    # Draw a little starburst burst at that coordinate
    for _ in range(8):
        t.forward(6)
        t.backward(6)
        t.right(45)

# Keep the window open
turtle.done()
