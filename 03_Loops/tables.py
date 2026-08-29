print("Normal table!")
i=1
n=int(input("Enter bottom end="))
t=int(input("Enter the table number:"))
while i<=n:
    print(f"{t}x{i}={i*t}")
    i=i+1
print("\n")

#reversed table:
print("Reversed table!")
n=int(input("Enter bottom end="))
t=int(input("Enter the table number="))
while n>=1:
    print(f"{t}x{n}={n*t}")
    n=n-1
