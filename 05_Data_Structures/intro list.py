l=[1,2,3,4,5,6]
print("l:",l)
counting=l.count(4)
print("count of 4:",counting)
indexing=l.index(4)
print("index of 4:",indexing)
append=l.append('hi')
print("append:",l)
insert=l.insert(3,'inserted')
print("insert:",l)
remove=l.remove(4)
print("remove:",l)
pop=l.pop()
print("poped value:",pop)
print("pop:",l)
pop1=l.pop(2)
print("pop1 value:",pop1)
print("pop with index value:",l)
fruits=['orange','mango','apple','banana']
print("fruits:",fruits)
fl=fruits+l
print("adding two list=",fl)
length=len(l)
print("lenght:",length)
fruits[3]='kiwi'
print('new=',fruits)
l.reverse()
print("reverse:",l)
l2=[5,6,3,8,5,9,2,4,1]
l2.sort()
print("sort:",l2)
fruits.sort()
print("fruits sorted:",fruits)
l2.sort(reverse=True)
print("sort + reverse:",l2)
fruits.sort(reverse=True)
print("sort + reverse:",fruits)
name='welcome to python classes'
names=name.split()
print("split:",names)
intro='myselfgyuvashreegiamgfromghosur'
Intro=intro.split('g')
print("spliting letters:",Intro)
b,*a,l=fruits
print("b:",b)
print("*a:",a)
print("l:",l)
a,*b=l2
print("*a:",a)
print("b:",*b)
del fruits
print("deleted full list:",fruits)



