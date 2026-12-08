# Level 3: Problem solving

# Calculate the average of three numbers.
n1=int(input("Enter first number: "))
n2=int(input("Enter second number: "))
n3=int(input("Enter third number: "))
average=(n1+n2+n3)/3
print(average)

# calculate the total marks and percentage of five subjects
s1=int(input("enter subject 1 marks:"))
s2=int(input("enter subject 2 marks:"))
s3=int(input("enter subject 3 marks:"))
s4=int(input("enter subject 4 marks:"))
s5=int(input("enter subject 5 marks:"))
total=(s1+s2+s3+s4+s5)
percentage=(total/500)*100
print(percentage)

# convert minutes into hours and minutes
Minutes=int(input("Enter minutes to convert into hours: "))
hour=Minutes//60
minutes=Minutes%60
print(f"{Minutes} minutes is {hour} hour {minutes} minutes as per 12 hour format")

# calculate your age in months (using 12 months per year)
Dob=int(input("enter date of birth year "))
current_year=int(input("enter current year"))
res=(current_year-Dob)
print(res) # in years
print(res*12)# in months 
