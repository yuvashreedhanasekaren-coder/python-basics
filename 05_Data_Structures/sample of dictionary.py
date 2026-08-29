fruits={'orange','mango','apple','banana'}
in_fun='orange' in fruits
print("in or not:",in_fun)
in_fun2='kiwi' in fruits
print("in or not:",in_fun2)
extra_Add=fruits.add('mango')
print("no extra adding:",extra_Add)
print(fruits)
n1={1,2,3,4,5,6,7,8,9}
n2={2,3,4,6,7,8,9,10}
diff=n1.difference(n2)
print("missing values in second set:",diff)
sys_diff=n1.symmetric_difference(n2)
print("canceling the same values, return diff values:",sys_diff)
N1={1,2,3,4,5,6,7,8,9,10}
N2={1,2,3,4,5}
super_set=N1.issuperset(N2)
print("super set:",super_set)
sub_set=N1.issubset(N2)
print("sub set:",sub_set)
sub_set2=N2.issubset(N1)
print("sub set:",sub_set2)
A={2,4,6,8}
B={1,3,5,7}
disjoint=A.isdisjoint(B)
print("disjoint:",disjoint)
