print("Welcome To My Quiz Game")
print("Interesting Game to Play")

player = input("Do you want to play the game? yes/no\n")

if player.lower() != "yes":
    print("Good Bye")
    quit()

name_player = input("Enter your name: ")

print("Let's start the Game :) ", name_player)

score = 0

# Question 1
answer = input("What does CPU stand for?\n")
answer = answer.replace(" ", "").lower()

if answer == "centralprocessingunit":
    print("Correct")
    score += 1
else:
    print("Wrong")


# Question 2
answer = input("What does GPU stand for?\n")
answer = answer.replace(" ", "").lower()

if answer == "graphicsprocessingunit":
    print("Correct")
    score += 1
else:
    print("Wrong")


# Question 3
answer = input("What does RAM stand for?\n")
answer = answer.replace(" ", "").lower()

if answer == "randomaccessmemory":
    print("Correct")
    score += 1
else:
    print("Wrong")


# Question 4
answer = input("What does ROM stand for?\n")
answer = answer.replace(" ", "").lower()

if answer == "readonlymemory":
    print("Correct")
    score += 1
else:
    print("Wrong")


# Question 5
answer = input("Is a mouse an input device or output device?\n")
answer = answer.replace(" ", "").lower()

if answer == "inputdevice":
    print("Correct")
    score += 1
else:
    print("Wrong")


# Final Score
print("\n-- QUIZ RESULT --")
print("You got", score, "out of 5 correct answers!")

percentage = (score / 5) * 100
print("Your score is", percentage, "%")
print("---------------------------------")
