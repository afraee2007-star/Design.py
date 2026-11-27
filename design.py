from turtle import *

bgcolor('black')
speed(0)
hideturtle()

for i in range(120):
    color('#00FFFF')
    circle(i)
    color('#A020F0')
    circle(i*0.7)
    right(5)
    forward(3)
done()
