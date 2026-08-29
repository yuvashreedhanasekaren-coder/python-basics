import random
import time

#function to determine to winner
def determine_winner(player_choice,computer_choice):
    if player_choice==computer_choice:
        return "IT'S TIE!!"
    elif (player_choice=="stone" and computer_choice=="scissors") or\
         (player_choice=="scissors" and computer_choice=="paper") or\
         (player_choice=="paper" and computer_choice=="stone"):
        return "---YOU ARE THE WINNER!!---"
    else:
        return "---COMPUTER WIN THE MATCH!!---"

#choice's
player_name=input("Your name:")
choice=["stone","scissors","paper"]
time_limt=5

print(f"WELCOME {player_name} TO PLAY THE STONE,PAPER,SCISSOR GAME!!")
print("Choose one:'STONE,PAPER,SCISSOR':-")

#main game loop
while True:
    #Get the player choice
    start_time=time.time()
    player_choice=input("Enter your choice:").lower()
    end_time=time.time()
    final_time=end_time-start_time

    if time_limt < final_time:
        print("TIME'S UP!!!, try again..")
    else:
        #validate the player input
        if player_choice not in choice:
            print("Invalid input!.. please!! Enter the 'STONE, PAPER or SCISSOR'")
            continue

        #random computer choice
        computer_choice=random.choice(choice)

        #display choice
        print(f"PLAYER CHOICE={player_choice}")
        print(f"COMPUTER CHOICE={computer_choice}")

        #determine winner(calling)
        result=determine_winner(player_choice,computer_choice)
        print(result)

        #ask the player to continue the game or not!
        player_wish=input("Do you want to continue the game or not(yes or no):-").lower()
        if player_wish != "yes":
            print("SEE YOU AGAIN,THANK YOU FOR PLAYING!!\n  GOOD BYE!!!")
            break
        
