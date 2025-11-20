# Name: ___________________
# Roll No: ________________
# Course: BCA
# Semester: 1st
# Subject: Problem Solving with Python
# Assignment: Unit-1 Mini Project
# Title: Student Profile Console App
# Date: ____________________

# --------------------------
# Task 1: Welcome Message
# --------------------------

print("\n----------------------------------------")
print("      WELCOME TO STUDENT PROFILE APP")
print("----------------------------------------")
print("This tool collects your details and generates a profile card.\n")


# --------------------------
# Task 2: Input & Variables
# --------------------------

full_name = input("Enter your Full Name: ")
roll_no = input("Enter your Roll Number: ")
program = input("Enter your Program (e.g., BCA): ")
university = input("Enter your University Name: ")
city = input("Enter your City: ")

age = int(input("Enter your Age: "))         # Type conversion
hobby = input("Enter your Hobby: ")

print("\nData recorded successfully!\n")


# --------------------------
# Task 3: Operators Demonstration
# --------------------------

print("----- OPERATORS DEMONSTRATION -----")

num1 = int(input("\nEnter first number: "))
num2 = int(input("Enter second number: "))

# Arithmetic
print("\nArithmetic Operations:")
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")
print(f"{num1} % {num2} = {num1 % num2}")
print(f"{num1} ** {num2} = {num1 ** num2}")
print(f"{num1} // {num2} = {num1 // num2}")

# Assignment
x = num1
print("\nAssignment Operators:")
x += 2
print("x += 2 →", x)
x -= 1
print("x -= 1 →", x)

# Comparison
print("\nComparison Operators:")
print(f"{num1} > {num2} = {num1 > num2}")
print(f"{num1} == {num2} = {num1 == num2}")

# Logical
print("\nLogical Operators:")
print(f"{num1} > 5 and {num2} > 5 = {num1 > 5 and num2 > 5}")
print(f"{num1} > 5 or {num2} > 5 = {num1 > 5 or num2 > 5}")
print("not(num1 > num2) =", not(num1 > num2))

# Identity
print("\nIdentity Operators:")
print("num1 is num2 =", num1 is num2)
print("num1 is not num2 =", num1 is not num2)

# Membership
text_sample = "BCA Python Student"
print("\nMembership Operators (sample text: 'BCA Python Student'):")
print("'Python' in text_sample =", "Python" in text_sample)
print("'java' not in text_sample =", "java" not in text_sample)


# --------------------------
# Task 4: Strings & Formatting
# --------------------------

print("\n----- STRING OPERATIONS -----")

print("Uppercase Name:", full_name.upper())
print("Lowercase City:", city.lower())
print("Title Case Hobby:", hobby.title())
print("Strip Example:", "   Hello Python   ".strip())
print("Replace Example:", university.replace(" ", "_"))

print("\nUsing escape characters:")
print("Name:\t", full_name)
print("City:\n", city)
print("Displaying quotes: \"Python Programming\"")


# --------------------------
# Task 5: Final Profile Output
# --------------------------

print("\n----------------------------------------")
print("           STUDENT PROFILE SYSTEM       ")
print("----------------------------------------")
print(f"Name:\t\t {full_name}")
print(f"Roll No:\t {roll_no}")
print(f"Course:\t\t {program}")
print(f"University:\t {university}")
print(f"City:\t\t {city}")
print(f"Age:\t\t {age}")
print(f"Hobby:\t\t {hobby}")
print("----------------------------------------")
print("Welcome to Python Programming!")
print("----------------------------------------\n")


# --------------------------
# Task 6: Bonus Task
# --------------------------

save = input("Do you want to save your profile? (yes/no): ")

if save.lower() == "yes":
    with open("student_profile.txt", "w") as file:
        file.write("----- Student Profile -----\n")
        file.write(f"Name: {full_name}\n")
        file.write(f"Roll No: {roll_no}\n")
        file.write(f"Course: {program}\n")
        file.write(f"University: {university}\n")
        file.write(f"City: {city}\n")
        file.write(f"Age: {age}\n")
        file.write(f"Hobby: {hobby}\n")
        file.write("----------------------------\n")

    print("\nProfile saved successfully in student_profile.txt!")

else:
    print("\nProfile not saved.")

print("\nThank you for using the Student Profile App!")
