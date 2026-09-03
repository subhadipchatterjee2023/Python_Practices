#1 Write a Python program that prints the following text exactly as it appears

print("Python is fun")
print("\"Quotes\" and 'single quotes' can be tricky")
print('''"Quotes" and 'single quotes' can be tricky''')

# 2. For a business create 3 variables to store- name, age and city. 
# They print a sequence that uses these variables.
store_name = "Tech Solutions"
age = 5
city = "New York"
print(f"Welcome to the store {store_name} whose age is {age} years and located in {city}")
print("Welcome to the store " + store_name + " whose age is " + str(age) + " years and located in " + city)
