def add(x, y):
    return x+y
def sub(x, y):
    return x-y
def mul(x, y):
    return x*y
def div(x,y):
    if y!=0:
        return x/y
    return"cannot divide by zero"

num1=float(input("Enter first number: "))
num2= float(input("Enter second number: "))
op = input("choose(+, -, *, /): ")
if op=="+":
    print(add(num1,num2))
elif op=="-":
    print(sub(num1,num2))
elif op=="*":
    print(mul(num1,num2))
elif op=="/":
    print(div(num1, num2))
else:
    print("invalid!")