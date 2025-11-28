import random

name = (input("What is your name? "))

print("Good luck", name)

words = ['rainbow', 'computer', 'science', 'programming',
         'python', 'mathematics', 'player', 'condition',
         'reverse', 'water', 'board', 'geeks']

word = random.choice(words)

print("Guess the character!")

guess = " "

turn = 12

while turn > 0:
     failed = 0

     for char in word:
        
        if char in guess:
            print(char, end=" ")
            
        else:
            print("_")
            print(char, end=" ")
            
            failed +=1

        if failed == 0:
            print("You win!")
            
            print("The word is ", word)
            break
        
        print()
        
        Guess = (input("guess a character: "))
    
        guess += guess
        
        if guess not in word:
             
             turn -= 1
             
        print("Wrong")

        print("You have",+ turn, 'more guesses')

        if turn == 0:
            
             print("You loose!")
                   
             print("\n Better luck next time")
             
             print("\n Thanks for playing this game. Have a nice day!")
        
        
         
        
             
         
         
        
                  