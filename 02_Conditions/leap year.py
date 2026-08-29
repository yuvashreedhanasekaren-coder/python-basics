'''year=int(input("enter the year:"))
if year%4==0:
    print("it's leap year")
else:
    print("it's not a leap year")'''


year=int(input("Enter the year:"))
if year%4==0 and year%100!=0 or year%400==0:
    print("it's leap year")
else:
    print("it's not a leap year")
