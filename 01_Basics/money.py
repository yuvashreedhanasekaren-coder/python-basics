money=int(input("YOUR MONEY:"))
note100=money//100
print("100 notes:",note100)
rem1=money%100
note50=rem1//50
print("50 notes:",note50)
rem2=rem1%50
note20=rem2//20
print("note 20:",note20)
rem3=rem2%20
note10=rem3//10
print("note 10:",note10)
rem4=rem3%10
note5=rem4//5
print("note 5:",note5)
rem5=rem4%5
note2=rem5//2
print("note 2:",note2)
rem6=rem5%2
print("Remining:",rem6)




