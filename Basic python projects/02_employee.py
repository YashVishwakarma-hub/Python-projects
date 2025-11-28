# class Calculator:
#     def __init__(self,num):
#         self.number = num

#     def square(self):
#         print(f"The value of square is{self.number} square in {self.number **2}")
    
#     def squareRoot(self):
#         print(f"The value of squareRoot is{self.number} squareRoot in {self.number **3}")

#     def cube(self):
#         print(f"The value of cube is{self.number} cube in {self.number **0.8}")
        
# a = Calculator(4)
# a.square()
# a.squareRoot()
# a.cube()
    
'''project by Mr_Myster
Check out our yt channel 
link in readme file'''

import turtle   #importing turtle mofdule

colors = ['red', 'yellow', 'green', 'purple', 'orange', 'blue']     #setting the colors


t = turtle.Pen()
t.shape('turtle')       #setting the shape of the pen as turtle
turtle.bgcolor('black')     #setting the bg color as black
for x in range(200):
    t.pencolor(colors[x%6])     #using the different colors form color
    t.width(x//20)
    t.forward(x)
    t.left(50)