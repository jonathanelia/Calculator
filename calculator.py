def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

def calculator():
    print("=== Simple Calculator ===")
    while True:
        print("\nEnter 'quit' to exit")
        num1 = input("Enter first number: ")
        if num1.lower() == 'quit':
            break
        operator = input("Enter operator (+, -, *, /): ")
        num2 = input("Enter second number: ")
        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            print("Invalid number!")
            continue
        if operator == '+':
            print(f"Result: {add(num1, num2)}")
        elif operator == '-':
            print(f"Result: {subtract(num1, num2)}")
        elif operator == '*':
            print(f"Result: {multiply(num1, num2)}")
        elif operator == '/':
            print(f"Result: {divide(num1, num2)}")
        else:
            print("Invalid operator!")

if __name__ == "__main__":
    calculator()
