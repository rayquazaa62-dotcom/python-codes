um1 = int(input("enter ur 1st number: "))
# num2 = int(input("enter ur 2nd number: "))
# def #n #1
# multi(a,b):
#     print("multiply of a and b is",a*b)
# multi(num1,num2)

# 2
# num = int(input("enter ur number: "))
# def numbers(x):
#     if num%2==0:
#         print("even")
#     else:
#         print("odd")
# numbers(num)
# #3
# n1=int(input("enter num"))
# def factorial(n):
#     result = 1
#     for i in range(1,n+1):
#         result *= i
#     return result
# print(factorial(n1))
# #4
# num1 = int(input("enter ur 1st number"))
# num2 = int(input("enter ur 2nd number"))
# num3 = int(input("enter ur 3rd number"))

# def number(a,b,c):
#     if num1<=num2<=num3 or num2<=num1<=num3:
#         print(num3)
#     elif num2<=num3<=num1 or num3<=num2<=num1:
#         print(num1)
#     else:
#         print(num2)

# number(num1,num2,num3)

# 5
# word = input("ur word: ")
# def word_rev(s):
    # return s[::-1]
# print(word_rev(word))

# 6
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count
input_string = input("enter string")
print(count_vowels(input_string))