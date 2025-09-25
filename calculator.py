#calculator
num1 = float(input("enter first number : "))
operation = input("enter operation(+,-,*,/): ")
num2 = float(input("enter second number: "))


if operation == "+":
    print ("result = ",num1+num2)
elif operation =="-":
    print ("result = ",num1-num2)
elif operation =="*":
    print("result = ",num1*num2)
elif operation == "/":
    print("result = ",num1/num2)
else:
    print("invalid operation enterd")