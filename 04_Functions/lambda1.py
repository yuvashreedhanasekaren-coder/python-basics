#without using lambda
'''def add_two_nums(a,b):
    return a+b
print(add_two_nums(2,4))'''


#using lambda (short form of function)
'''add_two_nums = lambda a , b: a + b
print(add_two_nums(20,40))

#self invoke
#print((lambda a,b: a+b)(4,4))'''

square = lambda x: x**2
print (square(3))
cube = lambda x: x**3
print (cube(3))


#multi variable
'''multi_variable=lambda a,b,c: a**2-3*b+4*c
print(multi_variable(4,3,2))'''

'''def power(x):
    return lambda n: x**n
cube = power(2)(3)  #function power now need 2 arguments to runs, in separate rounded in order given value
print(cube)
two_power_of_five= power(2)(5)
print(two_power_of_five)'''
