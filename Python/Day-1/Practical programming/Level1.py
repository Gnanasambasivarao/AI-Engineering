# Basic programming Level 1


# Print name, age, educational backgroung
First_name=input("Enter your first name: ")
last_name=input("Enter your surname ")
age=int(input("Enter age:"))
education_background=input("Enter your degree name: ")
Course=input("Enter your course details: ")
batch=input("Enter batch :")

print("--------Personal information-----------")
print(f"| name:  {last_name+First_name}      ")
print(f"| age:  {age                  }      ")
print(f"| educational: {education_background}")
print(f"| course :  {Course}                 ")
print(f"| Batch:  {batch}                    ")
print("---------------------------------------")

# Print career goal
career_goal=input("Enter your Future career goal: ")
print(career_goal)

#  Create five different variables 
laptop_name=input("Enter laptop name: ")
model=input("Enter lapptop model: ")
win_version=int(input("Enter Window version: "))
Ram_used=input("Enter the ram used: ")
Purpose=input("Enter the purpose of laptop: ")
print(laptop_name,"\n",model,"\n",win_version,"\n",Ram_used,Purpose)


# Dispaly the data type of each variable using type()
print(type(laptop_name))
print(type(win_version))
print(type(Purpose))
print(type(Ram_used))
print(type(age))
print(type(First_name))
print(type(last_name))
print(type(education_background))
print(type(Course))
print(type(batch))
print(type(career_goal))


# calculate the sum of two numbers
number1=int(input("Enter first number: "))
number2=int(input("Enter second number: "))
print(f"Sum of {number1} and {number2} is {number1+number2}")
