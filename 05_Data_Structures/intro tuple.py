'''no index,remove,add,insert....it's inmutable'''
fruits=('orange','mango','apple','banana')
length=len(fruits)
print("length:",length)
have='apple' in fruits
print("having or not:",have)
not_have='kiwi' in fruits
print("having or not:",not_have)
count=fruits.count('apple')
print("counting:",count)
index=fruits.index('apple')
print("indexing:",index)

fruit=list(fruits)
print("converting into list:",fruit)
insert=fruit.insert(3,'kiwi')
print("insert:",fruit)

fruits=tuple(fruit)
print("converting into tuple:",fruits)
veg=('tomato','potato','cabbage','onion')
adding=fruits+veg
print("adding:",adding)












