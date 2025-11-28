# class mother:
#     mothername = ""

#     def mother(self,mothername):
#         self.mothername = mothername

# class father:
#     fathername = ""

#     def father(self,fathername):
#         self.fathername = fathername

# class son(father,mother):
#     def parent(self):
#         print("fathername:",self.fathername)
#         print("mothername:",self.mothername)

# s1 = son()
# s1.fathername = "Binod vishwakarma"
# s1.mothername = "shanti Devi"
# s1.parent()
    
# class Grandfather:
#     def __init__(self,Grandfathername):
#         self.Grandfathername = Grandfathername

# class father(Grandfather):
#     def __init__(self,fathername,Grandfathername):
#         self.fathername = fathername
#         Grandfather.__init__(self,Grandfathername)
        
# class son(father):
#     def __init__(self,sonname,fathername,Grandfathername):
#         self.sonname = sonname
#         father.__init__(self,fathername,Grandfathername)

#     def print_name(self):
#         print("Grandfathername:",self.Grandfathername)
#         print("Fathername:",self.fathername)
#         print("sonname:",self.sonname)
        
# s1 = son("Rishabh vishwakarma","Binod vishwakarma","Shambhu vishwakarma")
# print(s1.Grandfathername)
# s1.print_name()
    
# class parent:
#     def fun1(self):
#         print("Function is in parent class")

# class child1(parent):
#     def fun2(self):
#         print("function is in  parent the child1")
        
# class child2(parent):
#     def fun3(self):
#         print("function is in parent the child2")
        
# object1 = child1()
# object2 = child2()
# object1.fun1()
# object1.fun2()
# object2.fun1()
# object2.fun3()


    

        