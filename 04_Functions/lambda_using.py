#without lambda
num=[-4,-3,-2,-1,0,00,1,2,3,4]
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
print("other than negative r postive:",other)
