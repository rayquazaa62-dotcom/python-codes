import math

num = int(input("enter a num: "))
temp= num
total = 0

while temp>0:
        digit = temp%10
        total+= math.factorial(digit)
        temp//=10

if total ==num:
    print(num,"is a strong number")
else:
    print(num,"is not a strong num")