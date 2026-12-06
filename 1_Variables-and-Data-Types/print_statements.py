name = "Sahil"
age = 29
gender = "male"

print(name)
print("Hello",name) #This will print name after adding a gap(space) after Hello
print("Hello",  name) #This will also print the same output
print("Hello ",name) #This will add extra space after Hello
print("Hello",name,"your age is",age,"your gender is",gender)
print("Hello " + name + " your gender is " + gender)
# print("Hello " + name + " your gender is " + gender + " your age is " + age) #This will throw error as we are using addition where everything else is a str and age variable contains int data type
print("______________________________________________________________________________________")
print(name,age,gender)
print(name,age,gender,sep="--")
print("______________________________________________________________________________________")
print(name)
print(age)
print(gender)
print("======================================================================================")
print(name,end=" ")
print(age,end=" ")
print(gender)
print("______________________________________________________________________________________")
print(f"Hello my name is {name}, my age is {age} years and my gender is {gender}")
print("======================================================================================")
print(f"Hello my name is {name}, my age is {age} years, my age after 3 years will be {age+3} and my gender is {gender}")
print(age)