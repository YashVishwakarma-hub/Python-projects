import random

print("Winning rules of Rock, paper and scissors\n"
       + "Rock v/s scissors => paperwins \n"
       + "scissors v/s paper => Rockwins \n"
       + "Rock v/s paper => Scissorswins \n"
)
while(True):
       print("Enter a choice 1 \n for rock and \n for paper and \n for scissors")
       
       choice = int(input("user turn: "))
       
       while choice > 3 and choice < 1 :
              print(int(input("Enter a valid input: ")))

       if choice == 1:
              choice_name = "Rock" 
       elif choice == 2 : 
              choice_name = "paper"
       else:
              choice_name = "scissors"
       
       print("user choice is" + "choice_name")
       print("\n Now its computer turn....") 

       comp_choice = random.randint(1, 3)

       while comp_choice == choice:
              comp_choice == random.randint(1, 3)
              
       if comp_choice == 1:
              comp_choice_name = "Rock"
       elif comp_choice == 2: 
              comp_choice_name == "paper"
       else:
              comp_choice_name == "scissorss"

       print("computer choice is:" + comp_choice_name)
       
       print(choice_name + "v/s"+ comp_choice_name)
       
       if choice == comp_choice:
              print("Draw=>" , end = "")
              result = "Draw"
              

       if choice == 1 and comp_choice == 3:
              choice == 3 and comp_choice == 1 
              print("rockwins =>", end= "")
              result = "rock"

       elif choice == 2 and comp_choice == 1:
              choice ==1 and comp_choice ==2 
              print("paperwins=>" , end= "")
              result = "paper"
       else:
              print("scissorswins=>", end= "")

       if result == "Draw":
              print("<== It is a tie ==>")
       elif result == "rock": 
              print("<== userwins ==>")
       else:
              print("<== comp_wins ==>")

       print("Do you want to play again (Y/N)")
       
       ans = input.lower()
       if ans == "n":
              break
       
       print("Thanks for playing ")
              
       


       
              
              
       

       
       
       

             
