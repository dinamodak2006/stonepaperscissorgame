import random
game=("rock","paper","scissor")

print("-----Rock,Paper & Scissor Game----")
print()
print("Enter Your Choice(Rock, Paper, Scissor)")
print("*NOTE*--->TO QUIT PRESS Q")
while True:
    answer=random.choice(game)
    player=input("Enter Your Choice-> ").lower()
    if player==answer:
         print(f"You={player} and Computer={answer}")
         print("It's a Tie!(*< *)")
    else:
        
        if player=="rock" and answer=="scissor":
            print(f"You={player} and Computer={answer}")
            print("You Win! :)")
        elif player=="paper" and answer=="rock":
            print(f"You={player} and Computer={answer}")
            print("You Win! :)")
        elif player=="scissor" and answer=="paper":
            print(f"You={player} and Computer={answer}")
            print("You Win! :)")
        else:
            if player=="q":
                print()
                break;
            elif player in game:
                 print(f"You={player} and Computer={answer}")
                 print("You Lose! :(")
            else:
                print("Are You Serious (-< -)")
                print("Enter Your Choice(Rock, Paper, Scissor)")
                print()
            
            
        
            

print("-----Thanks You For Playing!-----")




        
