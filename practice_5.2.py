from turtle import *
from math import *
import turtle

t = turtle.Turtle()
w = turtle.Screen()

xc = int(input())  # x-координата центра окружности
yc = int(input())  # y-координата центра окружности
r = int(input())   # радиус окружности
x = int(input())   # x-координата точки
y = int(input())   # y-координата точки

t.penup() # поднять перо
t.goto(xc, yc)
t.pendown()  # опустить перо
t.circle(r)

t.penup()
t.goto(x, y)
t.pendown()
t.dot()

d = sqrt((x-xc)**2 + (y-yc)**2)

if d < r:
    print('Точка находится внутри окружности')
elif d == r:
    print('Точка лежит на окружности')
else:
    print('Точка находится за пределами окружности')

w.mainloop()
