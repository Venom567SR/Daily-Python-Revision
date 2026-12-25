# How to take input
'''
num = input()
print(num)
'''
# But since we saw it gives the feeling of code getting stuck it's better to write:
'''
num = input("Enter a number: ")
print(num)
'''
# Since the input is str data type by default, we can't do mathematical operations, for example
'''
num1 = input("Enter number1 for addition operation: ")
num2 = input("Enter number2 for addition operation: ")
print(num1 + num2)
'''
# So we need to do type conversion for doing mathematical operations while taking input from user
num1 = int(input("Enter number1 for addition operation: "))
num2 = int(input("Enter number2 for addition operation: "))
print(f"The addition of {num1} & {num2} is {num1 + num2}")