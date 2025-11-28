import random
print("Winning rules of rock, paper and scissors game as follow as  \n"
                                        + "rock vs paper -> paperwins\n"
                                        + "rock vs scissors -> rockwins \n"
                                        + "paper vs scissors -> scissorswins \n ")

while(True):
    print("Enter a choice \n1 for rock, \n2 for paper and \n3 for scissors")

    choice = int(input("user turn:"))

    while(choice > 3 or choice < 1):
        choice = int(input("Enter a valid input"))
        
    if choice == 1:
        choice_name = "rock"
    elif choice == 2:
        choice_name = "paper"
    elif choice == 3:
        choice_name = "scissors"

    print("user choice is" + choice_name)
    print("\n Now its computer turn......")
    
    comp_choice = random.randint(1,3)
    
    while comp_choice == choice:
        comp_choice = random.randint(1,3)

    if comp_choice ==1:
        comp_choice_name = "rock"
    elif comp_choice == 2:
        comp_choice_name = "paper"
    elif comp_choice == 3:
        comp_choice_name = "scissors"
    
    print ("computer choice is :" + comp_choice_name)
    
    print (choice_name + "v/s" + comp_choice_name)

    if choice == comp_choice:
        print("Draw =>", end="")
        result = "Draw"

    if ((choice == 1 and comp_choice ==2)or
       (choice == 2 and comp_choice == 1)):
        print("paperwins =>", end="")
        result = "paper"

    elif ((choice == 1 and comp_choice == 3)or
         (choice == 3 and comp_choice == 1 )):
        print("rockwins =>", end="")
        result = "rock"
    else:
        print("scissorswins =>", end="")

    if result == "Draw":
        print("<== tie ==>")
    if result == choice_name:
        print("<== userwins ==>")
    else: 
        print("<== computerwins ==>")
              
    print("Do you want to play again? (Y/N)")
    
    ans = input().lower
    if ans == 'n':
        break
    

    print("\n Thanks for playing this game. Have a nice day")
    
         

    