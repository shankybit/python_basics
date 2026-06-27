nums = [9,12,33,21,44]
count = 0

for n in nums:
    if n % 5 == 0:
        print(n)
        count+=1 
else:
    if count == 0:
        print("not found")
