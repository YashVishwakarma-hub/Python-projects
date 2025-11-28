class Person:
    
    def __init__(self,name,id,salary):
        self.name = name 
        self.id = id 
        self.salary = salary

    def getName(self):
        return self.name
        
    
    def display(self):
        return False
    
class Employee(Person):
    
    def __init__(self,name,id,salary):
        self.name =name
        self.id = id
        self.salary = salary
        
    def getName(self):
        return self.name

    
    def display(self):
        return True

emp = Person("Monika",3456,20000)
print(emp.getName(),emp.display())

p = Person("Shanti",8906,10000)
print(p.getName(),p.display())

# class person(object):
    
#     def __init__(self,name,idnumber):
#         self.name = name
#         self.idnumber = idnumber

#     def display(self): # subclassing is calling the constructor
#         print(self.name)
#         print(self.idnumber)

# class Employee(person):
    
#     def __init__(self,name,idnumber,salary,post):
#         self.salary = salary
#         self.post = post
        
#         person.__init__(self,name,idnumber)
        
        
# a = Employee("Rohit",5678,500000,"Manager")
# a.display()
        
# class Base1(object):
    
#     def __init__(self):
#         self.str1 = "Hello"
#         print("Base1")
        
# class Base2(object):
    
#     def __init__(self):
#         self.str2 = "Good morning"
#         print("Base2")

# class derived(Base1,Base2):
    
#     def __init__(self):
        
#         Base1.__init__(self)
#         Base2.__init__(self)
#         print("Derived")
        
#     def printstrs(self):
#         print(self.str1,self.str2)
        
# a = derived()
# a.printstrs()
        
class Base(object):
    
    def __init__(self,name):
        self.name = name 

    def getName(self):
        return self.name
    
class Child(Base):
    
    def __init__(self,name,age):
        Base.__init__(self,name)
        self.age = age
    
    def getage(self):
        return self.age

class Grandchild(Child):
    
    def __init__(self,name,age,address):
        Child.__init__(self,name,age)
        self.address = address

    def getaddress(self):
        return self.address

g = Grandchild("Alka", 23 ,"Rajdhanwar")
print(g.getName(),g.getage(),g.getaddress())

class person(object):
    
     def getName(self,name,age):
        self.name = name
        self.age = age

class Employee(person):
    
    def getName(self,name,age,address):
        self.address = address
        
    def display(self):
        return self.address
    
emp = Employee()
print(emp.Name(),emp.display())

p = person()
print(p.getName(),p.display())

    
         
    
        
