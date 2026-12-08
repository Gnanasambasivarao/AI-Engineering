# Arithmetic operators are used to do operation by values aand operands
'''
There are 7 major operators to be used in python:
    1 > Arithmetic opertors
    2 > Assignment operator
    3 > comparision operator
    4 > logical operator
    5 > Bitwise operator
    6 > Identity operator
    7 > Membership operator
'''

# 1 Arithmetic operator 
a=10
b=20
print(a+b)  # adddition
print(a-b)  # subtraction
print(a/b)  # division 
print(a*b)  # multiplication
print(a%b)  # modulus
print(a//b) # floor division
print(a**b) # exponentional

# 2 Assignment operator
a+=10
print(a)
a-=10
print(a)
a*=10
print(a)
a//=b
print(a)
a%=b
print(a)

# 3 comparision operator
print(a==b)
print(a>b)
print(a>=b)
print(a<b)
print(a<=b)
print(a!=b)

# Logical operator
x= True
y= False
print(x and y)#Logical AND returns True if both the operands are true
print(x or y) #Logical OR returns True if either of the operands is true
print(not x) #Logical NOT returns the opposite of the operand
print(not y) #Logical NOT returns the opposite of the operand

# Bitwise operator
a=10 #In binary 1010
b=5 #In binary 0101
print(a & b) #Bitwise AND returns 1 if both the bits are 1
print(a | b) #Bitwise OR returns 1 if either of the bits is 1
print(a ^ b) #Bitwise XOR returns 1 if the bits are different
print(~a) #Bitwise NOT returns the complement of the bits
print(a << 2) #Bitwise left shift shifts the bits to the left, multiple by 2
print(a >> 3) #Bitwise right shift shifts the bits to the right by the specified number of positions, dived by 2

# Identity operator: Is and  Is not 
# Check weather both the object memory are same then it prints true else false
a=[10,20,30]
b=[10,20,30]
c=a
print(a==b) # it check the values so it is called as equality and prints true
print(a is b) # it return false because the a object is stored in one memory and b is stored in another memory 
print(a is not b) # it return true because 2 objects are stored in different memory 
print(a is c) # it returns true because both C, A share single memory object 

# Membership operator:
# In this operation it will check does the the target values is in given elements through " In and not In"
print("membership")
name="samba"
print("a" in name) # true
print("sam" in name) #true
print("si" in name) #false
print("siva" not in name) #true
print("sa" not in name) # false