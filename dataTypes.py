# Print
print ("Hello World!")

# Variables
a=10
b='name'

#data types
print(type(a)) # <class 'int'>
print(type(b)) # <class 'str'>

# Check if a variable is of a certain data type
print(isinstance(a, str)) # False
print(isinstance(b, str)) # True

# Check if a variable is of a certain data type (multiple types)
print(isinstance(a, (int,float))) # True