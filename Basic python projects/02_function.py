# class C2dvec:
#     def __init__(self,i, j):
#         self.icap = i
#         self.jcap = j

#     def __str__(self):
#         return f"{self.icap}i + {self.jcap}j"
        
# class C3dvec(C2dvec):
#     def __init__(self, i, j, k):
#         super().__init__(i,j)
#         self.kcap = k
        
#     def __str__(self):
#         return f"{self.icap}i + {self.jcap}j + {self.kcap}k"

# v2d = C2dvec(1,5)
# v3d = C3dvec(2,3,9)
# print(v2d)
# print(v3d)

# class Employee:
#     salary = 1000
#     increment =1.5
#     @property
#     def salaryAfterincrement(self):
#         return self.salary * self.increment

#     @salaryAfterincrement.setter
#     def salaryAfterincrement(self,sai):
#          self.increment =  sai/self.salary

# e = Employee()
# print(e.salaryAfterincrement)

# print(e.increment)
# salaryAfterincrement = 3000
# print(e.increment)
    

class complex:
    def __init__(self, r, i):
        self.real = r
        self.imaginary = i

    def __add__(self,c):
        return complex (self.real + c.real , self.imaginary + c.imaginary)
    
    def __mul__(self, c):
        mulReal = (self.real*c.real - self.imaginary * c.imaginary)
        mulImg = (self.real*c.imaginary - self.imaginary * c.real)
        return complex (mulReal,mulImg)

    def __str__(self):
        return f"{self.real} + {self.imaginary}i"
    

c1 = complex(2, 4)
c2 = complex(7, 2)
print(c1 + c2)
print(c1 * c2)

    