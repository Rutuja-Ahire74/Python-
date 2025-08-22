# filter out even number
# square the list of even number
# Addition of all square number

from functools import reduce

data = [2,76,56,87,83,45,34,2,66,45,67,43,23,54,87,80,76,54,25,34,34,87,65,45,34,45,65]

def is_even(n):
    return n % 2 ==0

def square (n):
    return n * n

def add(x,y):
    return x+y

even_number = filter(is_even,data)

squared_number =  map(square,even_number)

result = reduce(add,squared_number)
print(result)