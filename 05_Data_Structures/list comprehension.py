''''num_list=[1,2,3,4,5,6]
even=[i for i in num_list if i%2==0]
print(even)
odd=[i for i in num_list if i%2!=0]
print(odd)

print(list(filter(lambda num:num%2==0,num_list)))

ans=[(i,i*i,i*i*i) for i in num_list ]
print(ans)


#----
num_list=[45,-23,-67,26,89,-21]
neg=[i for i in num_list if i<0]
pos=[i for i in num_list if i>0]
print(neg)
print(pos)

num_list=[45,-23,-67,26,89,-21]
p=[]
n=[]
for i in num_list:
    if i>0:
        p.append(i)
    else:
        n.append(i)

print(p)
print(n)'''


#TASK:
num_list=[1,2.3,4,-3,8.5,9,56,9,-8,9,-1]
int_list=[i for i in num_list if type(i)==int]
print("INTEGER:",int_list)

float_list=[i for i in num_list if type(i)==float]
print("FLOAT:",float_list)

even_list=num_list%2==0
print("EVEN NUMBER:",even_list)

odd_list=num_list%2!=0
print("ODD NUMBER:",odd_list)

neg=[i for i in num_list if i<0]
print("NEGATIVE NUMBER:",neg)

pos=[i for i in num_list if i>0]
print("POSITIVE NUMBER:",pos)

