#lambda function,higher order,
def square(num):
    return num ** 2

def cube(num):
    return num **3

def transform(num_list,item):
    result=[]
   
    for i in range(len(num_list)):
        result.append(item(num_list[i]))
    return result
   
mylist =[2,5,6 ,7]
print(transform(mylist,cube))
print(transform(mylist,square))


#----
num_list=[1,2,3,4,5,6]
print(list(map(lambda num :num **3,num_list)))



