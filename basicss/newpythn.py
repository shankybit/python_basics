

square_result = []

def square_numbers(numbers):
    for n in numbers:
        print('square ' + str(n*n))
        square_result.append(n*n)


arr = [2,4,5,6]

square_numbers(arr)
print('result ' + str(square_result))