# Level 2 of my daily practise:

# Create a program that take name and age from user
name = input("enter Name: ")
age=int(input("Enter age: "))
print(f"Name is {name} and age is {age}") # Print take user value

# calculate the sum, difference,multiplication and divison of two numbers
n1=int(input("Enter first number"))
n2=int(input("Enter second number"))
print(n1+n2) #sum
print(n1-n2) #difference
print(n1*n2) # Multiplication
print(n1/n2) # Division 

# create a simple calculator
n3=int(input("Enter first number"))
n4=int(input("Enter second number"))
print(n3+n4) #sum
print(n3-n4) #difference
print(n3*n4) # Multiplication
print(n3/n4) # Division 
print(n3%n4) #modulus
print(n3//n4) # floor Division 

# convert celsius temp to fahrenheit
'''
Formula : 
C-->F  Fahrenheit= (C * 9/5)+32 
F-->C  Celsius= (F-32)*(5/9) 
'''
celsius=int(input("Enter temperature in celsius: "))
fahrenheit=(celsius*(9/5))+32
print(fahrenheit)

# calculate area of rectangle 
length=int(input("Enter length of rectangle: "))
Breath =int(input("Enter Breath of rectangle: "))
area=length*Breath
print(f"Area of rectanlge is {area}")
