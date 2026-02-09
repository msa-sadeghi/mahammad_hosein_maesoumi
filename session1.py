# print("Hello world")

# number1 = 12

# name = 'salaam'
# print(name[0])
# print(name[1])
# print(name[-1])
# print(name[len(name) - 1])

# name = input("enter a name: ")
# print(name[-1])


# x = int(input("enter a number: "))
# if x % 2 == 0:
#     print(f"{x} is even")
# else:
#     print(f"{x} is odd")


a = int(input("enter a number: "))
b = int(input("enter a number: "))
op = input("enter + - * /  :  ")

if op == "+":
    print(f"{a} + {b} = {a + b}")
elif op == "-":
    print(f"{a} - {b} = {a - b}")
elif op == "*":
    print(f"{a} * {b} = {a * b}")
elif op == "/":
    print(f"{a} / {b} = {a / b}")
else:
    print(f"{op} is not valid")

