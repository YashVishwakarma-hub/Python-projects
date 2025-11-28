# class Vector:
#     def __init__(self, vec):
#         self.vec = vec

#     def __str__(self):
#         str1 = ""
#         index = 0
#         for i in self.vec:
#             str1 += f" {i}a{index} +"
#             index +=1
#         return str1[:-1]

#     def __add__(self, vec2):
#         newlist = []
#         for i in range(len(self.vec)):
#             newlist.append(self.vec[i] + vec2.vec[i])
#             return Vector(newlist)


# v1 = Vector([1, 4])
# v2 = Vector([4, 5])
# print(v1+v2)

# l = [1, 2, 3, 56, 25, 90, 6, 7]
# sample = filter(lambda a: a%5==0,l)
# print(list(sample))

class Programmer:
    def __init__(self,name, salary, skills):
        self.name = name
        self.salary = salary
        self.skills = skills

    def fun (self):
        print("The name of the programmer:", (self.name))
        print("and salary is: ", (self.salary))
        print("skills is:", (self.skills))

        

a = Programmer("Yash vishwakarma",20000, "Transcriptionist")
a.fun()

from functools import reduce
l = [2, 45, 7, 88, 103]
a = reduce(max, l)
print(a)