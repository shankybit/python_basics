x = int(input("Number to be entered "))

i = 1
while i<=x:
    if i%3==0 or i%5==0:
        print("no")
        i+=1
        continue
    print(i)
    i+=1

print("bye")


for i in range(1,x):
    if i%4==0:
        print("no")
        continue
    print(i)

print("bye bye")