# class Complex:
#     def __init__(self,r, i):
#         self.real = r
#         self.imaginary = i 

#     def __add__(self, c):
#         return Complex(self.real + c.imaginary , self.imaginary + c.real)
    
#     def __mul__(self, c):
#         mulReal = (self.real *c.imaginary - self.imaginary * c.real)
#         mulImg = (self.imaginary*self.real - self.real* self.imaginary)
#         return Complex(mulReal, mulImg)

#     def __str__(self,c): 
#         return f"{self.real} +{self.imaginary}"

# c1 = complex(2, 9)
# c2 = complex(5,8)
# print(c1 + c2)
# print(c1 * c2)

# return f"{self.vec[0]}i + {self.vec[1]}j + {self.vec[2]


# class Vector:
#     def __init__(self, vec):
#         self.vec = vec

#     def __str__(self):
#      str1 = ""
#      index = 0
#      for i in self.vec:
#         str1 += f"{i}a{index} +"
#         index += 1
#         return str1[:-1]
    
#     def __add__(self, vec2):
#         newlist = []
#         for i in range(len(self.vec)):
#             newlist.append(self.vec[i] + vec2.vec[i])
#             return Vector(newlist)
    
#     def __mul__(self, vec2):
#        sum = 0
#        for i in range(len(self.vec)):
#            sum += (self.vec[i] * vec2.vec[i])
#            return sum
    
#     def __len__(self):
#         return len(self.vec)

# v1 = Vector([1, 4, 6])
# v2 = Vector([4, 5, 7])
# print(v1+v2)
# print(v1*v2)
# # print(v1)
# print(v2)

import random
randNumber = random.randint(1, 100)
userGuess = None
guesses = 0 

while(userGuess  != randNumber):
    userGuess = int(input("Enter your guess: "))
    guesses += 1
if(userGuess==randNumber):
    print("You guessed it right!")
else:
    if(userGuess>randNumber):
        print("You guess it wrong! Enter a larger number")
    else:
        print("You guess it wrong! Enter a smaller number")
        
print(f"You guesses in {guesses} guesses")
with open("hiscore.txt", "r") as f:
    hiscore = int(f.read())
    
if(guesses>hiscore):
    print("you guessed to broken a high score!")
    with open("hiscore.txt", "w") as f:
        f.write(str(guesses))
        

    

    





        



     


