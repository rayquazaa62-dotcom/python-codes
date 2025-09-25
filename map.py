# #reduce
# from functools import reduce
# def add (x,y):
#     return x+y
# numbers =[1,2,3,4,5]
# sum_numbers = reduce(add,numbers)
# print(sum_numbers)
# # filter
# def is_even(x):
#     return x%2==0
# number =[1,2,3,4,5,6]
# even_numbers = list(filter(is_even,number))
# print(even_numbers)
# # map
# def square(x):
#     return x*x
# number =[1,2,3,4,5]
# squared = list(map(square,number))
# print(squared)
f= open("data.txt","r")
print(f.readline(10))
f.closed()

