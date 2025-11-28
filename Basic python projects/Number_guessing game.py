import random
import math

lower = int(input("Enter a lower: "))
upper = int(input("Enter a upper: "))

x = (random.randint(upper, lower))
print("\n \t you have only",
      round(math.log(upper - lower + 1, 2)),
      "chances to guess a integer!")

count = 0

while count < math.log(upper - lower + 1, 2):
    count += 1
    
    Guess = int(input("Enter a guess number: "))

    if x == Guess:
        print("Congratulation! you did it",
              count, "try it ")
        break

    elif x > Guess:
        print("You guessed too high!")

    elif x < Guess:
        print("You guessed too small!")
    
    if count >= (math.log(upper - lower + 1 ,2)):
        print("The number is %d" %x)
        print("\n Better luck next time.")

    print("\n Thanks for playing this game. Have a great day")
      