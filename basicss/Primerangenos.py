nums = 100
count = 0

for num in range(2, nums):
    count = 0
    for n in range(2, num):
        if num % n == 0:
            count += 1
    else:
        if count == 0:
            print(num)