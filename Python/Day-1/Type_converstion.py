# Type converstion: used to convert from one data type to another data types 
# As the user input input() function takes values as string so we use this type converstion to get required data type

# In python there are some commonly used tyep converts 
# Int(): used to convert to integer 
age=input("Enter age")
a=int(age) # stepwise conversion
print(a)

age1=int(input("Enter age1"))# converting the value while taking from the user.
print(age1)

# float: used to convert to decimal number
paid_amount=float(input("enter the amount paid: ")) # it will return decimal if user mention integer number 
print(paid_amount)

# str:In general input() take value in string if we work on numeric values we convert to string to run iteration 
name=str(input("Enter name "))
print(name)

# Bool() : to convert to boolean values either True or false 
height=bool(1)
weight=bool("")
print(height,weight)
