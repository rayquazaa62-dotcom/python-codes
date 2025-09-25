num1 = int(input("enter account balance: "))
num2 = int(input("with draw amount: "))
if num1>num2:
    if num2%100==0:
        print("transaction successful")
        print("balance amount:",num1-num2)
    else:
        print("invalid amount")
else:
    print("insufficient amount")

