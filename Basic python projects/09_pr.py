# # # favLang = {}
# # # a = input("Enter your favourite language Yash/n")
# # # b = input("Enter your favourite language Ankit/n")
# # # c = input("Enter your favourite language Harshita/n")
# # # d = input("Enter your favourite language Shubham/n")
# # # favLang['yash']
# # # favLang['Ankit']
# # # favLang['Harshita']
# # # favLang['Shubham']

# # class Employee:
# #     country = "India"
    
# #     def getshowdetails(self):
# #         print("This  is an employee")
        
# #     # def getInformation(self):
# #     #     print("The Salary of this employee ")
        
# # class programmer(Employee):
# #     language = "python"
# #     # company = "oppo"

# #     def getlanguage(self):
# #         print (f"The language is {self.language}")
        
# #     def getshowdetails(self):
# #         print("This is an programmer")
        
# # # e = Employee()
# # # e.showdetails()
# # # # e.getInformation
# # p = programmer()
# # p.showdetails()

# class Employee:
#     company = "Apollo"
#     salary = 5000
#     salarybonus = 400
#     # totalsalary = 5500
    
#     @property
#     def totalSalary(self):
#         return self.salary + self.salarybonus
    
#     @totalSalary.setter
#     def Salarybonus(self, val):
#         self.Salarybonus = val - self.Salary
    
# e = Employee()
# print(e.totalSalary)
# e.totalSalary = 5000

# print(e.salary)
# print(e.salarybonus)

class Number:
    
    def __init__(self,num1):
        self.num1 = num1
    
    def __add__(self,num2):
        print("Let's add")
        return self.num + self.num2
        
       
num1 = 67
num2 = 56
sum = num1 + num2
print(sum)

