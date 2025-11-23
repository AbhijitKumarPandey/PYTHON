a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))
c = int(input("Enter Third Number: "))

if (a >= b and a >= c):
    print("First Number is Largest:", a)
elif (b >= c):
    print("Second Number is Largest:", b)
else:
    print("Third Number is Largest:", c)


