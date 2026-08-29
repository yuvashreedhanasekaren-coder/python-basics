fruits='apples'
a=fruits[0]
print("fruits[0]-",a)
b=fruits[1]
print("fruits[1]-",b)
c=fruits[-1]
print("fruits[-1]-",c)
d=fruits[-3]
print("fruits[-3]-",d)
e=fruits[0:5]
print("fruits[0:5]-",e)
f=fruits[-4:-1]
print("fruits[-4:-1]-",f)
g=fruits[1:]
print("fruits[1:]-",g)
h=fruits[:5]
print("fruits[:5]-",h)
i=fruits[:]
print("fruits[:]-",i)
j=fruits[0:5:2]
print("fruits[:5]-",j)
k=fruits[::-1]
print("fruits[:5]-",k)
l=fruits.upper()
print("captial:",l)
m='YUVASHREE'
print(f"small latters:{m.lower()}")
n='YuVaShReE'
print(f"small to big:{n.swapcase()}")
o='yuvashree'
print(f"first later captial:{o.capitalize()}")
p='iam yuvashree from ranipet'
print(f"first later captial:{p.title()}")
q=p.isalpha()
print("only alphabatic:",q)
r=o.isalpha()
print("only alphabatic:",r)
s='12345'
print(f"only digit:{s.isdigit()}")
t='yuvashree'
print(f"count:{t.count('e')}")
print(f"replacing:{t.replace('e','*')}")
print(f"strip the frist and last latter:{t.strip('ye')}")
u='    hello   '
print(f"strip the empty sapce:{u.strip()}")
v='weleewecome'
print(f"remove the particular latter at first and last only:{v.strip('we')}")
print(f"split the words where ever the latters comes:{v.split('e')}")
w='welcome to all'
print(f"split into separate strings:{w.split(' ')}")




