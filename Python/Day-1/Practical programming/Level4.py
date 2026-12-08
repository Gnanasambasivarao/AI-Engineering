# Student information system-Version1
'''
Input:
    1) Ask for student name 
    2) Ask for student age 
    3) Accept marks of 3 subjects
    4) calculate total marks 
    5) calculate average marks
    6) Display all the information 
'''
name=input("Enter full name: ")
age=int(input("Enter student age"))
s1=int(input("Enter subject 1 marks:  "))
s2=int(input("Enter subject 2 marks:  "))
s3=int(input("Enter subject 3 marks:  "))
total=s1+s2+s3
avg=total/3
print(f"Student Name : {name}")
print(f"Student age  : {age}")
print(f"Subjet 1 marks: {s1}")
print(f"Subjet 2 marks: {s2}")
print(f"Subjet 3 marks: {s3}")
print(f"total marks of all subjects are {total} out of 300")
print(f"Average  marks of all subjects:  {avg:.1f}")