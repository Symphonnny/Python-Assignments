import turtle
import random


#Simfany Steele
# CYB 267
# PYTHON PIZZA


large_dough = None


begin = input("Enter START to begin, or HELP for instructions").upper()

if begin == "HELP":
    print("ALL TRIGGERS:")
    print("- START: Begin the pizza preparation.")
    print("- FLATTEN: Flatten the dough.")
    print("- PEPPERONI, CHEESE, VEGETABLE: Prepare pizza ingredients.")
    print("- COOK: Cook the pizza.")
    print("- PRESENT: Present the pizza.")
elif begin == "START":
    small_dough = turtle.Turtle()
    small_dough.fillcolor(255/255, 222/255, 173/225)
    small_dough.begin_fill()
    small_dough.circle(50)
    small_dough.end_fill()

    flatten = input("Enter FLATTEN to flatten the dough").upper()
    if flatten == "FLATTEN":
        small_dough.clear()
        large_dough = turtle.Turtle()
        large_dough.begin_fill()
        large_dough.fillcolor(255/255, 222/255, 173/255)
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

    def do_ingredients(prepare):
        ingredients = prepare.split(',')
        for option in ingredients:
            if option == "PEPPERONI":
                for o in range(20):
                    x = random.uniform(-150, 150)
                    y = random.uniform(-50, 150)
                    pepper("red", 20, (x, y))
            elif option == "CHEESE":
                for o in range(20):
                    x = random.uniform(-150, 150)
                    y = random.uniform(-50, 150)
                    small_cheese("yellow", 30, (x, y))
            elif option == "VEGETABLE":
                for o in range(20):
                    x = random.uniform(-150, 150)
                    y = random.uniform(-50, 150)
                    veg((0/255, 128/255, 0/255), 30, (x, y))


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

    def draw_large_dough():
        large_dough.fillcolor((205/255, 133/255, 63/255))
        large_dough.begin_fill()
        large_dough.circle(200)
        large_dough.end_fill()

    small_circle(large_dough, 180, (0, -100), (255/255,215/255,0/255))

    ingredients = prepare.split(',')

    for option in ingredients:
        if option == "PEPPERONI":
            for o in range(20):
                x = random.uniform(-150, 150)
                y = random.uniform(-50, 150)
                pepper("red", 20, (x, y))
        elif option == "CHEESE":
            for o in range(20):
                x = random.uniform(-150, 150)
                y = random.uniform(-50, 150)
                small_cheese("yellow", 30, (x, y))
        elif option == "VEGETABLE":
            for o in range(20):
                x = random.uniform(-150, 150)
                y = random.uniform(-50, 150)
                veg((0/255, 128/255, 0/255), 30, (x, y))


    cooking = input("Enter COOK to cook pizza").upper()

    if cooking == "COOK" and large_dough is not None:
        turtle.tracer(0)
        turtle.bgcolor((255/255,69/255,0/255))
        large_dough.clear()
        draw_large_dough()
        small_circle(large_dough,180, (0, -85), (255/255, 215/255, 0/255))
        do_ingredients(prepare)

        large_dough.penup()
        large_dough.goto(0,-120)
        large_dough.color("white")
        large_dough.write("🔥🔥    🔥🔥", align="center", font=("Courier", 80, "normal"))

        turtle.update()


    serve = input("Enter PRESENT to now serve your pizza").upper()

    if serve == "PRESENT":
        turtle.bgcolor((95/255,158/255,160/255))
        large_dough.clear()
        draw_large_dough()
        small_circle(large_dough, 180, (0, -95), (255/255, 215/255, 0/255))
        do_ingredients(prepare)
        large_dough.write("ڪے  ڪے  ڪے", align="center", font=("Courier", 80, "normal"))
        turtle.update()

    turtle.exitonclick()

    turtle.done()

