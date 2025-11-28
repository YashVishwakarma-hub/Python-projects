# i = 0 
# while i<10: 
#    print("yes" + [i] )
#    i = i + 1

#    print("done")

# class Number:
    
#     def __init__(self,num):
#         self.num = num
        
#     def __add__(self,num2):
#         print("Let's add")
#         return self.num + self.num2.num
    
# sum = n1 + n2
# n1 = Number(4)
# n2 = Number(6)
# print(sum)

class Employee:
    company = "Image bazaar"
    salary = 20000
    location = "Guwhati New delhi"

    def getinformation(self,name,salary,location):
        self.name = name 
        self.salary = salary
        self.location = location
         
    @classmethod
    def getchangesalary(cls,sal):
        cls.changesalary = sal
        
    def getbiodata(self):
        print(f"Name of this employee is {self.name} and the salary is {self.salary} and location of the employee is {self.location}")

e = Employee()
e.getinformation("Nutan",10000,"Talkota, new delhi")
e.getbiodata()
defgetchangesalary = 50000
print(defgetchangesalary)

       
        
