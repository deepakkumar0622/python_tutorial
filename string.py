my_str="Deepakkumar"

# In operator
print("kumar" in my_str) # True
print("John" in my_str) # False

# Length of string
print(len(my_str)) # 12

# Index Position - Positive Indexing
print(my_str[0]) # D
print(my_str[1]) # e

# Index Position - Negative Indexing
print(my_str[-1]) # r
print(my_str[-2]) # a

# String concatenation
str1="Deepak"
str2="Kumar"
print(str1 + str2) # DeepakKumar

#String multiplication
print(str1*3) # DeepakDeepakDeepak

# String Augmented Assignment
str1 += " Kumar"
str1 += " is a good boy"
print(str1) # Deepak Kumar is a good boy

# String interpolation
name="Deepak"
print(f"My name is {name}") # My name is Deepak

#String slicing
fullName="Deepak Kumar"
print(fullName[0:6]) # Deepak
print(fullName[7:]) # Kumar

#step
print(fullName[0:6:2]) # Dpa

#reverse string using slicing
print(fullName[::-1]) # ramuK kapeeD

#String methods
my_str="Deepak Kumar"

#upper case
print(my_str.upper()) # DEEPAK KUMAR

#lower case
print(my_str.lower()) # deepak kumar

#capitalize
print(my_str.capitalize()) # Deepak kumar

#title case
print(my_str.title()) # Deepak Kumar

#strip
my_str="   Deepak Kumar   "
print(my_str.strip()) # Deepak Kumar

#replace
my_str="Deepak Kumar"
print(my_str.replace("Kumar", "Sharma")) # Deepak Sharma

#split
my_str="Deepak Kumar Sharma"   
print(my_str.split(" ")) # ['Deepak', 'Kumar', 'Sharma']

#startswith
my_str="Deepak Kumar"
print(my_str.startswith("Deepak")) # True

#endswith
my_str="Deepak Kumar"
print(my_str.endswith("Kumar")) # True

#find
my_str="Deepak Kumar"
print(my_str.find("Kumar")) # 6

#count
my_str="Deepak Kumar"
print(my_str.count("a")) # 2



# Workshop problem
first_name = 'John'
last_name = 'Doe'
full_name = first_name + ' ' + last_name
address = '123 Main Street'
address += ', Apartment 4B'
employee_age = 28
employee_info = full_name + ' is ' + str(employee_age) + ' years old'
print(employee_info)
experience_years = 5
experience_info = 'Experience: ' + str(experience_years) + ' years'
print(experience_info)
position = 'Data Analyst'
salary = 75000
employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: ${salary}'
print(employee_card)
employee_code = 'DEV-2026-JD-001'
department = employee_code[0:3]
print(department)
year_code = employee_code[4:8]
print(year_code)
initials = employee_code[9:11]
print(initials)
