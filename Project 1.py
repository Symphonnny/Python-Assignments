#Simfany Steele

import math
import random


#Math Portion Below

radius_of_circle = 1
side_of_square = 2
top_right_square = 1
area_of_circle = math.pi * (radius_of_circle**2)
top_right_circle = area_of_circle/4
area_of_square = side_of_square *side_of_square

#Function Below

def dart_in_circle(x,y):
    distance = math.sqrt(x**2 + y**2)
    return distance < radius_of_circle
    

#Input Portion Below

darts_thrown = int(input('Enter How Many Darts To Throw'))
darts_in_circle = 0


#Loop and IF statement Below

for darts in range(0, darts_thrown):
    x = random.random()
    y = random.random()

    if dart_in_circle(x,y):
        darts_in_circle = darts_in_circle + 1
    


# Print Ending

pi = darts_in_circle/darts_thrown * area_of_square
print(pi)



