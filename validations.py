
# ============================================================
# SECTION 1 — INTEGER INPUT VALIDATION
# Ask again until the user enters a valid whole number.
# ============================================================

def validate_number():
    while True:
        try:
            number = int(input("Enter an integer: "))
            return number

        except ValueError:
            print("Error: Please enter a valid integer.")


# Example:
# result = validate_number()
# print("Your number is:", result)


# ============================================================
# SECTION 2 — AGE INPUT VALIDATION
# Accept an integer from 18 to 100.
# ============================================================

def validate_age():
    while True:
        try:
            age = int(input("Enter your age: "))

            if 18 <= age <= 100:
                return age
            else:
                print("Age must be between 18 and 100.")

        except ValueError:
            print("Error: Please enter a whole number.")


# Example:
# age = validate_age()
# print("Accepted age:", age)


# ============================================================
# SECTION 3 — NAME VALIDATION
# Allows letters, spaces and hyphens, e.g. John Smith or
# Anna-Maria. Rejects empty input, digits and other symbols.
# ============================================================

def validate_name():
    while True:
        name = input("Enter your name: ").strip()

        # Replace hyphens with spaces, then check each word.
        words = name.replace("-", " ").split()

        if not words:
            print("Name cannot be empty.")

        elif all(word.isalpha() for word in words):
            return name

        else:
            print("Name can contain only letters, spaces and hyphens.")


# Example:
# name = validate_name()
# print("Accepted name:", name)




# ============================================================
# SECTION 4 — PASSWORD VALIDATION
# Requires 8+ characters, uppercase, lowercase, a digit
# and a special character.
# ============================================================

def validate_password():
    while True:
        password = input("Enter password: ")

        has_upper = any(char.isupper() for char in password)
        has_lower = any(char.islower() for char in password)
        has_digit = any(char.isdigit() for char in password)
        has_special = any(not char.isalnum() for char in password)

        if len(password) < 8:
            print("Password must contain at least 8 characters.")

        elif not has_upper:
            print("Password needs at least one uppercase letter.")

        elif not has_lower:
            print("Password needs at least one lowercase letter.")

        elif not has_digit:
            print("Password needs at least one digit.")

        elif not has_special:
            print("Password needs at least one special character.")

        else:
            return password


# Example:
# password = validate_password()
# print("Password accepted.")




# ============================================================
# SECTION 5 — EMAIL VALIDATION (BASIC)
# A simple classroom check for @ and a dot after @.
# This is not a complete email-address standard validator.
# ============================================================

def validate_email():
    while True:
        email = input("Enter email: ").strip()

        if " " in email:
            print("Email cannot contain spaces.")

        elif "@" not in email or "." not in email:
            print("Email must contain @ and a dot.")

        elif email.count("@") != 1:
            print("Email must contain exactly one @.")

        elif email.index("@") == 0 or email.rfind(".") < email.index("@") + 2:
            print("Please enter a valid email format.")

        elif email.endswith("."):
            print("Email cannot end with a dot.")

        else:
            return email


# Example:
# email = validate_email()
# print("Accepted email:", email)





# ============================================================
# SECTION 6 — POSITIVE PRICE / DECIMAL NUMBER VALIDATION
# Accepts decimal values such as 19.99, but not zero or less.
# ============================================================

def validate_price():
    while True:
        try:
            price = float(input("Enter price: "))

            if price > 0:
                return price
            else:
                print("Price must be greater than zero.")

        except ValueError:
            print("Error: Please enter a valid number, e.g. 19.99.")


# Example:
# price = validate_price()
# print("Accepted price:", price)






# ============================================================
# SECTION 7 — STUDENT CLASS: VALIDATION METHODS
# Checks the values already stored in the Student object.
# ============================================================

class Student:
    def __init__(self, name, age, student_id):
        self.name = name
        self.age = age
        self.student_id = student_id

    def validate_name(self):
        words = self.name.replace("-", " ").split()
        return bool(words) and all(word.isalpha() for word in words)

    def validate_age(self):
        return 18 <= self.age <= 100

    def validate_student_id(self):
        return self.student_id.isdigit() and len(self.student_id) == 5

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)


# Example:
# student = Student("Nazar", 24, "12345")
# if (student.validate_name()
#         and student.validate_age()
#         and student.validate_student_id()):
#     student.display_info()
# else:
#     print("Invalid student information.")





# ============================================================
# SECTION 8 — STUDENT CLASS: INPUT VALIDATION INSIDE METHODS
# The object asks for input and only stores valid values.
# ============================================================

class StudentInput:
    def __init__(self):
        self.name = ""
        self.age = 0

    def get_name(self):
        while True:
            name = input("Enter student name: ").strip()
            words = name.replace("-", " ").split()

            if words and all(word.isalpha() for word in words):
                self.name = name
                return
            else:
                print("Enter a name using letters, spaces or hyphens.")

    def get_age(self):
        while True:
            try:
                age = int(input("Enter student age: "))

                if 18 <= age <= 100:
                    self.age = age
                    return
                else:
                    print("Age must be between 18 and 100.")

            except ValueError:
                print("Please enter a whole number.")

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Example:
# student = StudentInput()
# student.get_name()
# student.get_age()
# student.display()






# ============================================================
# SECTION 9 — BANK ACCOUNT CLASS: VALIDATING AMOUNTS
# Demonstrates validation in __init__, deposit() and withdraw().
# ============================================================

class BankAccount:
    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Balance cannot be negative.")

        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be greater than zero.")
        else:
            self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be greater than zero.")

        elif amount > self.balance:
            print("Insufficient balance.")

        else:
            self.balance -= amount

    def display_balance(self):
        print("Balance:", self.balance)


# Example:
# account = BankAccount(500)
# account.deposit(100)
# account.withdraw(200)
# account.display_balance()






# ============================================================
# SECTION 10 — NESTED FUNCTION: NAME VALIDATION
# validate_name() exists only inside register_student().
# ============================================================

def register_student_name():
    def validate_name(name):
        words = name.replace("-", " ").split()
        return bool(words) and all(word.isalpha() for word in words)

    name = input("Enter student name: ").strip()

    if validate_name(name):
        print("Registration successful.")
    else:
        print("Invalid name.")


# Example:
# register_student_name()






# ============================================================
# SECTION 11 — NESTED FUNCTION: AGE VALIDATION
# The nested function returns True or False.
# ============================================================

def register_student_age():
    def validate_age(age):
        return 18 <= age <= 100

    while True:
        try:
            age = int(input("Enter age: "))

            if validate_age(age):
                print("Age accepted.")
                return age
            else:
                print("Age must be between 18 and 100.")

        except ValueError:
            print("Please enter a whole number.")


# Example:
# age = register_student_age()






# ============================================================
# SECTION 12 — NESTED FUNCTION: PASSWORD VALIDATION
# Uses a nested helper function to check the password.
# ============================================================

def create_account():
    def validate_password(password):
        if len(password) < 8:
            return False

        if not any(char.isupper() for char in password):
            return False

        if not any(char.islower() for char in password):
            return False

        if not any(char.isdigit() for char in password):
            return False

        if not any(not char.isalnum() for char in password):
            return False

        return True

    while True:
        password = input("Enter password: ")

        if validate_password(password):
            print("Account created.")
            return password
        else:
            print("Password does not meet the requirements.")


# Example:
# password = create_account()






# ============================================================
# SECTION 13 — NESTED FUNCTIONS: MULTIPLE VALIDATIONS
# One outer function contains several validation functions.
# ============================================================

def register_student():
    def validate_name(name):
        words = name.replace("-", " ").split()
        return bool(words) and all(word.isalpha() for word in words)

    def validate_age(age):
        return 18 <= age <= 100

    def validate_id(student_id):
        return student_id.isdigit() and len(student_id) == 5

    # Validate name.
    while True:
        name = input("Enter name: ").strip()
        if validate_name(name):
            break
        print("Invalid name.")

    # Validate age.
    while True:
        try:
            age = int(input("Enter age: "))
            if validate_age(age):
                break
            print("Age must be between 18 and 100.")
        except ValueError:
            print("Please enter a whole number.")

    # Validate student ID.
    while True:
        student_id = input("Enter student ID: ").strip()
        if validate_id(student_id):
            break
        print("Student ID must contain exactly 5 digits.")

    print("Registration successful.")
    print("Name:", name)
    print("Age:", age)
    print("Student ID:", student_id)


# Example:
# register_student()







# ============================================================
# SECTION 14 — UNIVERSAL INPUT VALIDATION TEMPLATE
# A basic pattern: repeat input until it is a valid integer.
# ============================================================

def universal_integer_input():
    while True:
        value = input("Enter value: ").strip()

        if value == "":
            print("Input cannot be empty.")

        else:
            try:
                number = int(value)
                return number

            except ValueError:
                print("Input must contain a valid integer.")


# Example:
# result = universal_integer_input()
# print("Valid value:", result)


# ============================================================
# SECTION 15 — QUICK VALIDATION REFERENCE
# Useful string checks and what each one means.
# ============================================================

# value.strip() == ""             -> empty or whitespace-only input
# value.isdigit()                 -> all characters are digits
# value.isalpha()                 -> all characters are letters
# value.isalnum()                 -> all characters are letters or digits
# value.isupper()                 -> all cased letters are uppercase
# value.islower()                 -> all cased letters are lowercase
# len(value)                      -> number of characters
# 5 <= len(value) <= 10           -> length from 5 to 10 inclusive
# any(c.isdigit() for c in value) -> at least one digit
# any(c.isupper() for c in value)-> at least one uppercase letter
# any(not c.isalnum() for c in value) -> at least one non-letter/digit
# "@" in value                    -> contains @
# " " not in value                -> contains no ordinary spaces
# number > 0                      -> number is positive
# 1 <= number <= 10               -> number is between 1 and 10



if __name__ == "__main__":
    print("Python Validation Cheat Sheet")
    print("Open this file and uncomment one Example line to test a section.")
