import turtle

#Simfany Steele
# CYB 267
# PYTHON PIZZA

#Emojis Below



begin = input("Enter START to begin, or HELP for instructions").upper()



if begin == "START":
    small_dough = turtle.Turtle()
    small_dough.circle(50)
    flatten = input("Enter FLATTEN to flatten the dough").upper()
    if flatten == "FLATTEN":
        small_dough.clear()
        large_dough = turtle.Turtle()
        large_dough.penup()
        large_dough.goto(0, -120)
        large_dough.pendown()
        large_dough.circle(200)
        turtle.mainloop()
            
        

    
