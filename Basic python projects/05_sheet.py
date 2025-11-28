# # class animals:
# #     animalstype = "lion"

# # class pets:
# #     petstype = "parrot"

# # class dog():
# #     @staticmethod
# #     def bark():
# #         print("The dog is a pretty")

# # d = dog()
# # d.bark()

# class complex:
    
#     def __init__(self, r ,i):
#         self.real = r
#         self.imaginary = i
        
#     def __add__(self,c):
#         return complex(self.real + c.real, self.imaginary + c.imaginary)
    
#     def __mul__(self, c):
#         mulReal = self.imaginery*c.imaginary - self.real*c.real
#         mulimg = self.real * self.imaginary + self.imaginary*self.real
#         return complex(mulReal,mulimg)

#     def __str__(self):
#         if self.imaginary<0:
#             return f"{self.real}-{-self.imaginary}i"
#         else: 
#             return f"{self.real}+ {self.imaginary}i"


# c1 = complex(1, 4)
# c2 = complex(2, 6)
# print(c1 + c2)
# print(c1 * c2)

# class Dog:
#     attr1 = "mammal"
#     attr2 = "dog"

#     def fun(self):
#         print('I m',self.attr1)
#         print("I m", self.attr2)

# Rodger = Dog()

# print(Rodger.attr1)
# Rodger.fun()

# class person:
    
#     def __init(self,name):
#         self.name = name
        
#     def say_hi(self):
#         print("Hello,my name",self.name)

# p = person()
# p.say_hi()
# print(person.say_hi("yash"))




class dog:
    animal = "Dog"

    def __init__(self,breed,):
        self.breed = breed 
        
        
    def setcolor(self,color):
         self.color = color

    def getcolor(self,color):
        return self.color

Rodger = dog()
Rodger.setcolor("brown")
print(Rodger.getcolor("brown"))

class Addition:
    first = 100000
    second = 2000
    answer = 0

    def __init(self,f,s):
        self.f = f
        self.s = s
    
    def display(self):
        print("first number"+ str(self.first))
        print("second number"+ str(self.second))
        print("Addition of two number"+ str(self.answer))

    def calcualte(self):
        self.answer = self.first + self.second
        
number = Addition()

number.calcualte()
number.display()

class geeks:
    
    def __init__(self):
        self.name = "YASHRAJ"

    def print_geek(self):
        print(self.name)

g = geeks()
g.print_geek()

class Employee:
    
    def __init(self):
        print("Employee is created!")

    def __del__(self):
        print(" Destructor called Employee is deleted!")
        
E = Employee()
del()

class Employee:
    
    def __init(self):
        print("Employee is created!")

    def __del__(self):
        print("Destructor called employee is deleted!")
        
    def creating_object(self):
        print("making a object")
        
        object = Employee()
        print("function end")
        return object
    
    print("calling the creating a object")
    object = Employee()
    print("program end")
        
class A:
    
    def __init__(self,bb):
        self.b = bb
        
class B:
    def __init__(self):
        self.a = A(self)

    def  __del__(self):
        print("Employee died!")

    def fun():
        b = B()
    fun()
    