# num1= int(input("enter ur number"))
# num2 = int(input("enter ur 2nd number"))
# for i in range(num1,num2):
#     if i%2==0:
#         print(i)

numbers=[1,3,7,10,5,8]
for num in numbers:
    if num % 2 == 0:
        print("first even number found:",num)
        break

    else:
        print("no even numbers found")