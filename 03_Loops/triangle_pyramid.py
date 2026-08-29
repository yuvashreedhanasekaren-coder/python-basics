# Triangle star pattern (as shown in the image)
# Run this in Python IDLE

n = int(input("n value: "))

for i in range(1, n + 1):
    # leading spaces for alignment
    spaces = "  " * (n - i)
    # stars with spacing
    stars = "*  " * i
    print(spaces + stars)
