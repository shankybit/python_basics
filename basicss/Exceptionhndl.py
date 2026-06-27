
a = 5
b = 3

try:
    print(a/b)
    k = int(input("Enter a number"))
    print(a/k)
except Exception as e:
    print("Hey you cannot divide number by zero")
    print(e)
finally:
    print("Resource closed")

print("Bye")

