import random
import time
random_choice=random.randint(1,3)
chance=3
time_limit=5
for i in range(chance):
    print(f"Attempt={i}/{chance}")
    start_time=time.time()
    #print(start_time)
    user_choice=(input("Guess a number:"))
    end_time=time.time()
    #print(end_time)
    time_taken=end_time-start_time
    if time_limit<time_taken:
        print("TIME'S UP!!") 
    else:
        try:
            if  random_choice==int(user_choice):
                print("CORRECT!!\n YOU ARE THE WINNER OF THE MATCH!!")
                break
            else:
                print("WRONG!..")
        except:
            print("PLEASE ENTER THE VALID NUMBERS!!\n  NUMBERS ONLY ACCPECTABLE!")
    if i==chance-1:
        print("YOUR CHANCES ARE OVER!!\n  YOUR ARE OUT!!!")
        break
print("computer random choice:",random_choice)

