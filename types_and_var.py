#This is a simple Python program that demonstrates the use of different data types and variables. It defines a string variable for the name, an integer variable for the age, and a float variable for the height. Finally, it prints out a formatted string that includes these variables.

# Creating a variable called name and assigning it a string value.
name = "Tolbert Maina"
# Creating a variable called age and assigning it an integer value.
age = int(666)
height = float(1.05)
print(f"Hello, my name is {name}, I am {age} years old and {height} meters tall.")

# crreating a script that calculates what my will be in 5 years
age_in_5_years = age + 5
print(f"In 5 years, I will be {age_in_5_years} years old." "\n", "\n")

# Calculating the area of a rectangle

#Create a variable that takes a floating point input from the user for the length of a rectangle.
print("***This program calculates the area of a rectangle.***" "\n")
length = float(input("Please enter ther length:  ")) 

#Create a variable that takes a floating point input from the user for the lengtght of a rectangle.
height = float(input("Please enter the height  here:  ")) 

#Storing the area of a rectangle in a variable called area_of_rectangle by multiplying the length and height variables.
area_of_rectangle = length * height 
print(f"The area of a {height} X {length} rectangle is: {area_of_rectangle} " "\n" )

#Using different arithmetic operations

decl = str(input("Please enter a number:  "))
print(f"I bet you are: {decl * 2}  times awesome!" "\n")