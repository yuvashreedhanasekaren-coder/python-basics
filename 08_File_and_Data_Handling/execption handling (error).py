#basic:
'''try:
    a=int(input("enter a:"))
    b=int(input("enter b:"))
    print(a/b)

except:
    print('something went wrong')'''

#2.given the wanted error
'''try:
    a=int(input("enter a:"))
    b=(input("enter b:"))
    print(a+(b))
    print(a/int(b))


except ZeroDivisionError:
    print("divisior should not be zero")
except TypeError:
    print("Type error occured")
except ValueError:
    print("Value error has occured")
else:
    print("I will reach after sucessful try")
finally:
    print("I will reach always")'''

#3.'expection' will take correct error which is occur
'''try:
    name=input("Enter your name:")
    year_born=input("Year you born:")
    age=2025 - int(year_born)
    print(f"Your are {name}, and Your age is {age}")
except Exception as e:
    print(e)'''

#4.i will raise the error when the condition wrong
'''def check_age(age):
    if age < 0 or age > 100:
        raise ValueError("Invalid Age")   #raise a bulit-in valuError
    print(f"Age is valid: {age}")

try:
    age=int(input("Enter age:"))
    check_age(age)
except ValueError as e:
    print(f"Error: {e}")  #o/p: Error: Age caannot be negative'''


'''def check_age(age):
    if age < 18:
        raise ValueError("Invalid Age, not eligiable for vote!")   #raise a bulit-in valuError
    print(f"eligible for vote: {age}")

try:
    age=int(input("Enter age:"))
    check_age(age)
except ValueError as e:
    print(f"Error: {e}")'''


#5.using class
class InvalidAgeException(Exception):
    pass

try:
    age=int(input("Enter an age:"))
    if age < 18:
        raise InvalidAgeException("Exception occurred: you are young!")
    else:
        print("Eligible to vote")

except InvalidAgeException as e:
    print(e)

class InvalidfeesException(Exception):
    pass

try:
    fees=int(input("Enter a fees:"))
    if fees < 10000:
        raise InvalidfeesException("Exception occurred: your fees is not accpected!")
    else:
        print("your fees is accpected")

except InvalidfeesException as f:
    print(f)
    
    
