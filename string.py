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

# String methods workshop problem
email = 'alice.johnson@company.com'
print(f'Email: {email}')

at_position = email.find('@')
print(f'Position of @: {at_position}')

username = email[:at_position]
print(f'Username: {username}')

has_at = '@' in email
print(f'Has @ symbol: {has_at}')

has_com = '.com' in email
print(f'Has .com: {has_com}')

messy_name = '  sARaH dAVis  '
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = '  SARAH.DAVIS@COMPANY.COM  '
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f'Name badge: {name_badge}')

at_pos = clean_email.find('@')
email_user = clean_email[:at_pos]

print(f'Email: {clean_email}')
print(f'Username: {email_user}')

display_name = email_user.replace('.', ' ').title()
print(f'Display name: {display_name}')

phone = '123-456-7890'
phone_clean = phone.replace('-', '')
print(f'Phone with dashes: {phone}')
print(f'Phone without dashes: {phone_clean}')

full_address = '123 Main Street, Springfield, IL'
address_parts = full_address.split(', ')
print(f'Address parts: {address_parts}')

rejoined = ' | '.join(address_parts)
print(f'Rejoined: {rejoined}')

employee_code = 'EMP-2024-SD'
starts_with_emp = employee_code.startswith('EMP')
ends_with_com = clean_email.endswith('.com')

print(f'Code: {employee_code}')
print(f'Starts with EMP: {starts_with_emp}')
print(f'Clean email: {clean_email}')
print(f'Ends with .com: {ends_with_com}')

dot_count = clean_email.count('.')
dash_count = employee_code.count('-')

print(f'Dots in email: {dot_count}')
print(f'Dashes in code: {dash_count}')