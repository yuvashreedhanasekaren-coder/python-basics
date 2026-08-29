n=int(input("Enter n:"))
i=2
prime=1
while i<n:
    if n%i==0:
        prime=0
        break
    i=i+1
if prime==1:
    print(f"{n} is prime")
else:
    print(f"{n} is not prime")
