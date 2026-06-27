nums=list(range(15))

for i in nums:
    if(i%5==0):
        continue
    print(i)
else:
    print("Not Found")