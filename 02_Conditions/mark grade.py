python=int(input("PYTHON mark:"))
HTML=int(input("HTML mark:"))
C=int(input("C mark:"))
Total=python+HTML+C
print(f"Total mark={Total}")
Average=Total/3
print(f"Average mark={Average}")
if Average>=85:
    print("Distinction")
elif Average>=65:
    print("First class")
elif Average>=45:
    print("Second class")
elif Average>=40:
    print("Third class")
else:
    print("you have an AREAR")

