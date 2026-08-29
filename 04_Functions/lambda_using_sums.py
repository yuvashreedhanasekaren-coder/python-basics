#without lambda
'''num=[-4,-3,-2,-1,0,00,1,2,3,4]
nlist=[]
plist=[]
other=[]
for i in num:  #-4,-3,-2,-1,0,00,1,2,3,4
    if i<0:
        nlist.append(i)
    elif i>0:
        plist.append(i)
    else:
        other.append(i)

print("negative value:",nlist)
print("postive value:",plist)
print("other than negative r postive:",other)'''

'''num=[1,2,3,4,5,6,7,8,9,0,34,45,67,76]
evenlist=[]
oddlist=[]
for i in num:  #1,2,3,4,5,6,7,8,9,0,34,45,67,76
    if i%2==0:
        evenlist.append(i)
    else:
        oddlist.append(i)

print("even value:",evenlist)
print("odd value:",oddlist)'''

num=[3,5,7.6,87,23,9.5,4.8,9.7]
numerical_value=[]
float_value=[]
for i in num:  #3,5,7.6,87,23,9.5,4.8,9.7
    if type(float(i)):
        float_value.append(i)
    else:
        numerical_value.append(i)
        
print("float_value:",float_value)
print("numerical_value:",numerical_value)

#using lambda
'''num=[-4,-3,-2,-1,0,1,2,3,4]
a=[i for i in num if i>=0]
print(a)'''


