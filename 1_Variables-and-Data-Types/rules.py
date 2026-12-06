"""
+ Must start with a letter or an underscore (_)
+ Can contain letter, digit and underscores
- Cannot start with a digit
- Cannot use python keywords (if, else, elif, while, etc)
+ Variables are case-sensitive -> age != Age != AGE
"""

a=5
a1=6
#1a=7               Here this line is commented because "1a" is not a valid variable name and it will throw an error
_1a=8

print(a,a1,_1a)

print("------------------------------------------------------------------")

____=5
print(____)
# "_" is a valid variable name and having multiple underscores as a variable name is also valid
# Also it is not advised to have such kind of variable names as it will be very confusing in real life scenarios

_=10
print(_)
print(____ + _)
