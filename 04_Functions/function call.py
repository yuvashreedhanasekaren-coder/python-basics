#no args no returns
'''def greet():
    print("Hello all!")

greet()  #funcation call'''

#args and returns

  #1st method-string:
'''def greet(a):
    return 'hello ' + a

print(greet('nandhu'))
r=greet('yuva')
print(r)'''

  #2nd method-int:
'''def add(a,b):
    return a+b

print(add(1,2))
a=int(input("enter a"))
b=int(input("enter b"))
result=add(a,b)
print(f"addition={result}")'''


#arg but no return
'''def mul(a,b):
    print(f"Multiplication= {a*b}")

a=int(input("Enter a:"))
b=int(input("Enter b:"))
mul(a,b)
mul(2,4)'''

#no args but return
''''def cube():
    a=int(input("Enter a:"))
    return a*a*a

ans=cube()
print(f"Cube: {ans}")'''

#default args

  #1st method - string
'''def greet(n='yuva'):
    print('hello ' +n)

greet('rani')
greet()'''

  #2nd method - int
'''def add(a=2, b=2):   #without 1st value we can print but without 2nd value can't print
    return a+b         #compulsory we have to give 2nd value     

print(add(5,6))
print(add(10))
print(add())'''

#arbitary args
'''def count(*n):  #n=[89,45,67,23,54,13,98,30]
    c=0
    for i in n:  #[89,45,67,23,54,13,98,30]
        c=c+1   #c=1 c=2 c=3 c=4 c=5....
    return c

counting=count(89,45,67,23,54,13,98,30)
print(counting)'''

'''def add(*n):  #n=[89,45,67,23,54,13,98,30]
    s=0
    for i in n:  #[89,45,67,23,54,13,98,30]
        s=s+i   #c=89 c=134....
    return s

adding=add(89,45,67,23,54,13,98,30)
print(adding)'''

#key word args
def emp(**kwa):
    for key,item in kwa.items():
        print(key,item)

emp(name='rani', sid=123, city='hosur')




