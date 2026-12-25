print("_____________________________________________________________________________________")
print("-----------------------------EXPLICIT CONVERSION-------------------------------------")
print("_____________________________________________________________________________________")

num1 = "100"
num2 = "200"

print(num1)
print(num2)
print(num1 + num2)
print(f"The reason for this output is because of the type of num1 is {type(num1)} and num2 is {type(num2)}")

print("-----------------------------------------------------------------")
num3 = int(num1)
# print(num3 + num2)
print(f"The reason for this error is because of the type of num3 is {type(num3)} and num2 is {type(num2)}")
print("-----------------------------------------------------------------")

num4 = int(num2)
print(num3)
print(num4)
print(num3 + num4)
print(f"The reason for this output is because of the type of num3 is {type(num3)} and num3 is {type(num4)}")


print("_____________________________________________________________________________________")
print("------------------------------IMPLICIT CONVERSION------------------------------------")
print("_____________________________________________________________________________________")


num5="500"
num6="1000"

print(f"The value of num5 is {num5} & the type of num5 is{type(num5)}, similarly the value of num6 is {num6} & the type of num6 is{type(num6)}")

print(int(num5) + int(num6))

print(type(num5), sep="--")
print(type(num6))

print("-----------------------------------------------------------------")

num7=int("3")
num8=int("7")

print(num7, type(num7))
print(num8, type(num8))

print("-----------------------------------------------------------------")

num9 = 10.5
print(f"type of num9 is {type(num9)}")
num10 = int(num9)
print(type(num10))
print("-----------------------------------------------------------------")

num11 = 100.2
num12 = 100
num13 = num11+num12
print(f"Value of num13 is {num13} & type of num13 is {type(num13)}")
num14 = int(num11) + num12
print(f"Value of num14 is {num14} & type of num14 is {type(num14)}")