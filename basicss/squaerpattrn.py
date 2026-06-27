
# for i in range(4):
#     print()
#     x=i+1
#     for j in range(x):
#         print("# ",end="")

x = 5
for i in range(x):
    y = x-i
    for j in range(i):
        print(" ",end="")
    for j in range(y):
        print("#", end="")
    print()

