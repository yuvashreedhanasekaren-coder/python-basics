'''#normal triangle
for i in range(1,4):
    for j in range(1,i+1):
        print(i,end=' ')
    print("\n")'''

'''#reverse triangle
for i in range(4,0,-1):
    for j in range(1,i+1):
        print(i,end=' ')
    print("\n")'''


'''n=int(input("Enter n:"))
for i in range(1,n):
    for j in range(1,i+1):
        print(i,end=' ')
    print("\n")

for i in range(1,5):
    for j in range(4,i-1,-1):
        print(j,end=' ')
    print("\n")'''

row = 5
for a in range(1,row+1):
    line = ""
    for b in range(a):
        line+= "*"
    print(line)

row = 5
for a in range(row,0,-1):
    line = ""
    for b in range(a):
        line+= "*"
    print(line)

row = 5
for a in range(1, row + 1):
    line = ""
    for b in range(1, a + 1):
        line += str(b)
    print(line)

