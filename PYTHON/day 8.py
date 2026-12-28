# Program 1 – Greeting function
def greet(name):
    return f"Hello, {name} welcome to Python!!"
greet("lisha")

#Program 2 – Square and cube
def square(num):
    return num ** 2

def cube(num):
    return num ** 3
cube(3)
square(3)

# Program 3 – Even or odd
def check_number(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
print(check_number(4))
print(check_number(5))


# Program 4 – Simple calculator
def calculator(num1, num2, operation):
    if operation == "add":
        return num1 + num2
    elif operation == "subtract":
        return num1 - num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "divide":
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Division by zero."
    else:
        return "Invalid operation."

# Program 5 – Flexible calculator
def flexible_calculator(*args, operation):
    if operation == "add":
        return sum(args)
    elif operation == "subtract":
        result = args[0]
        for num in args[1:]:
            result -= num
        return result
    elif operation == "multiply":
        result = 1
        for num in args:
            result *= num
        return result
    elif operation == "divide":
        result = args[0]
        for num in args[1:]:
            if num != 0:
                result /= num
            else:
                return "Error: Division by zero."
        return result
    else:
        return "Invalid operation."

# Student information
def get_student_info(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

get_student_info(
    name="Lisha",
    age=21,
    major="AIML"
)

# Program 7 – Statistics helper
def calculate_statistics(*numbers):
    if not numbers:
        return "No numbers provided"

    return {
        "sum": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "maximum": max(numbers),
        "minimum": min(numbers)
    }
print(calculate_statistics(1, 2, 3, 4, 5))

#Program 8 – Return multiple values
def calculate(a, b):
    return a+b, a-b, a*b, a/b
addition, subtraction, multiplication, division = calculate(10, 5)
print(addition)
print(subtraction)
print(multiplication)
print(division)

# Program 9 – Flexible employee salary calculator
def calculate_salary(name, basic_salary, *, allowance=10, tax=5):
    allowance_amount = basic_salary * allowance / 100
    gross_salary = basic_salary + allowance_amount
    tax_amount = gross_salary * tax / 100
    final_salary = gross_salary - tax_amount
    return final_salary
print(calculate_salary("Lisha", 50000))

# Program 10 – Argument unpacking tests
def display_info(name, age, city):
    print(name, age, city)
display_info("Lisha", 21, "Bengaluru")
display_info(name="Lisha", age=21, city="Bengaluru")
data = ("Lisha", 21, "Bengaluru")
display_info(*data)
details = {
    "name": "Lisha",
    "age": 21,
    "city": "Bengaluru"
}
display_info(**details)
