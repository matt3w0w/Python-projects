import math

num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /, ^, sqrt): ")
num2 = float(input("Enter second number: "))

if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '/':
    result = num1 / num2
elif operator == '^':
    result = num1 ** num2
elif operator == 'sqrt':
    result = math.hypot(num1, num2)
else:
    print("Invalid operator")
    result = None

print("Result:", result)