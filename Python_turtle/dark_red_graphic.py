import turtle
turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)  # Set speed once, outside the loop
    
colors = ['red', 'dark red']
for number in range(400):
    t.forward(number + 1)
    t.right(89)
    t.pencolor(colors[number % 2])

turtle.done()   