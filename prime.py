num = int(input("enter ur num"))
count=0
for i in range(1,num+1):
    if(num%i==0):
        count+=1
if(count==2):
    print("it's a prime number")
else:
    print("it's not a prime number")