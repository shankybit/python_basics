#
# def is_even(n):
#     if(n % 2 == 0):
#         return n;
from functools import reduce
is_even = lambda a : a%2==0;


nums = [2,6,9,5,12,13];

evens = list(filter(is_even,nums));

doubles = list(map(lambda a:a*2, evens));

redd = reduce(lambda a,b: a+b, doubles);
print(evens);
print(doubles);
print(redd);
