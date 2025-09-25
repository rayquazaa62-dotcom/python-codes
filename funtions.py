#
def function_name():
    print("helloworld")
function_name()

#
def greet():
    print("welcome to python function!")
greet()
#
def greet_user(name):
    print("hello",name)
greet_user("hero")
#
def add(a,b):
    print("sum is :",a+b)
add(5,10)
#
def introduce(name,age):
    print(f"my name is{name}and iam {age} years old")
introduce(age=18,name="chandu")
#
def greet (name="guest"):
    print("hello,",name)
greet()
greet("chandu")