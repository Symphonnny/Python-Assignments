import turtle
import random

#Simfany Steele
# CYB 267
# PYTHON PIZZA




begin = input("Enter START to begin, or HELP for instructions").upper()



if begin == "START":
    small_dough = turtle.Turtle()
    small_dough.fillcolor(255/255, 222/255, 173/225)
    small_dough.begin_fill()
    small_dough.circle(50)
    small_dough.end_fill()
    flatten = input("Enter FLATTEN to flatten the dough").upper()
    if flatten == "FLATTEN":
        small_dough.clear()
        large_dough = turtle.Turtle()
        large_dough.fillcolor(255/255, 222/255, 173/255)
        large_dough.begin_fill()
        large_dough.penup()
        large_dough.goto(0, -120)
        large_dough.pendown()
        large_dough.circle(200)
        large_dough.end_fill()

print("Ingredients options: Cheese, Pepperoni, Vegetable")
prepare = input("Enter INGREDIENT to prepare pizza").upper()

# shapes below

def small_circle(turtle, radius, position, color):
    turtle.penup()
    turtle.goto(position)
    turtle.pendown()
    turtle.fillcolor(color)
    turtle.begin_fill()
    turtle.circle(radius)
    turtle.end_fill()

def small_square(turtle, length, position):
    turtle.penup()
    turtle.goto(position)
    for c in range(4):
        turtle.forward(length)
        turtle.right(90)
    turtle.end_fill()

def small_triangle(turtle, length, position, color):
    turtle.penup()
    turtle.goto(position)
    turtle.pendown()
    turtle.fillcolor(color)
    turtle.begin_fill()
    for t in range(3):
        turtle.forward(length)
        turtle.left(120)
    turtle.end_fill()


# ingredients below

def pepper(color, radius, position):
    pepp = turtle.Turtle()
    pepp.fillcolor(color)
    pepp.begin_fill()
    small_circle(pepp, radius, position, color)
    pepp.end_fill()

def small_cheese(color, length, position):
    cheese_turtle = turtle.Turtle()
    cheese_turtle.fillcolor(color)
    cheese_turtle.begin_fill()
    small_square(cheese_turtle, length, position)
    cheese_turtle.end_fill()

def veg(color,length,position):
    veggie_turtle = turtle.Turtle()
    veggie_turtle.fillcolor(color)
    veggie_turtle.begin_fill()
    small_triangle(veggie_turtle, length, position, color)
    veggie_turtle.end_fill()

small_circle(large_dough, 180, (0, -100), (255/255,215/255,0/255))

if prepare == "PEPPERONI":
    for p in range(20):
        x = random.uniform(-150,150)
        y = random.uniform(-50,150)
        pepper("red",20, (x,y))
if prepare == "CHEESE":
    for c in range(30):
        x = random.uniform(-150,150)
        y = random.uniform(-50, 150)
        small_cheese("yellow", 30, (x, y))
if prepare == "VEGETABLE":
    for t in range(50):
        x = random.uniform(-150,150)
        y = random.uniform(-50, 150)
        veg((0/255,128/255,0/255), 30, (x,y))

turtle.done()

