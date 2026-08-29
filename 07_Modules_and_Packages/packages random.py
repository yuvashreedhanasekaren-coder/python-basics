#random package:
'''import random
random_choice=random.randint(1,10)
user_choice=int(input("Guess a number:"))
print(random_choice)'''


'''import random
random_choice=random.randint(1,10)
user_choice=int(input("Guess a number:"))
if user_choice==random_choice:
    print("CORRECT!!")
else:
    print("WRONG..")
print(random_choice)'''


'''import random
random_choice=random.randint(1,10)
while True:
    user_choice=int(input("Guess a number:"))
    if user_choice==random_choice:
        print("CORRECT!!")
        break
    else:
        print("WRONG..")
print(random_choice)'''


'''import random
random_choice=random.randint(1,10)
ch=3
for i in range(0,ch):
    user_choice=int(input("Guess a number:"))
    if user_choice==random_choice:
        print("CORRECT!!")
        break
    else:
        print("WRONG..")
    if i==ch-1:
        print("YOUR CHANCES ARE OVER!!\nYOUR ARE OUT!!!")
        break
print(random_choice)'''


import random
random_choice=random.randint(1,10)
ch=3
for i in range(0,ch):
    user_choice=int(input("Guess a number:"))
    if user_choice==random_choice:
        print("CORRECT!!")
        if i==0:
            print("Your score is 30!!!")
        elif i==1:
            print("Your score is 20!!")
        else:
            print("Your score is 10!")
        break
    else:
        print("WRONG..")
    if i==ch-1:
        print("YOUR CHANCES ARE OVER!!\n  YOUR ARE OUT!!!")
        break
print("computer random choice:",random_choice)









