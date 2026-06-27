nums = [4,7,9,5,2]

for i in nums:
    print(i)

it = iter(nums)

print(it.__next__())

print(next(it))

itr = iter(nums)
counter = 0
while (counter < len(nums)):
    print(itr.__next__())
    counter += 1

