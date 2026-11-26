import random
import turtle

screen = turtle.Screen()
screen.colormode(255)
a = int(random.random()*255)  
b = int(random.random()*255)
c = int(random.random()*255)
screen.bgcolor(a,b,c)
turtle.done()
print(f"{a}:::{b}:::{c}")
print(2**3)
print(3//2)