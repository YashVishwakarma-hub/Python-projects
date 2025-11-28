
# # class Number:
    
# #     def __init__(self,num):
# #         self.num = num
        
# #     def __add__(self,num2):
# #         print("Let's add")
# #         return self.num + self.num2.num
    
# # sum = Number + Number
# # n1 = Number(4)
# # n2 = Number(6)
# # print(sum)

# class Employee:
#     company = "acer"
    
#     def __init__(self,name,salary,increment,skils):
#         self.name = name
#         self.salary = salary
#         self.increment = increment
#         self.skils = skils
        
#     def getshowdetails(self):
#         print(f"The employee name is {self.name} and salary is {self.salary} and increment is {self.increment} and the skils is {self.skils}")

# Rishabh = Employee("Rishabh",35000, 500000,"full stack Developer")
# # Rishabh.getshowdetails()

class train():
    print("Train is coming on 12:00PM in the afternoon")
        
class Employee(train):
    company = "NIKE"
    salary = 20000
    
    @classmethod
    def changesalary(cls,sal):
        cls.changesalary = sal
        
    def getlearntime(self):
        print(f"Learn anything and anytime")
        
    class Number:
        
        @property
        
        def __init__(self, num1):
         self.num1 = num1
         
        def __add__(self,value,num2):
            print("Let add the number")
            return self.num1 + self.num2

    def getlearn(self):
        print(f"Learning is power of knowledge")
    
class student:
    school = "SRI KRISHNA VIDYA MANDIR"

    def getfuturelearn(self):
        print(f"The best power is a knowledge")

num1 = 80
num2 = 20
sum = num1 + num2
print(sum)

e = Employee()
e.changesalary = 45000
print(e.changesalary)
e.getlearn()
s = student()
s.getfuturelearn()




