days=int(input("YOUR DAYS:"))
year=days//362
print("years:",year)
rem1=days%362
month=rem1//12
print("month:",month)
rem2=rem1%12
week=rem2//4
print("week:",week)
rem3=rem2%4
day=rem3//7
print("days:",day)
rem4=rem3%7
print("remining:",rem4)



