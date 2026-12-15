def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b
try:
    a = float(input("First number: "))
    b = float(input("Second number: "))
    op = input("Operation (+, -, *, /): ")

    if op == "+":
        print(add(a, b))
    elif op == "-":
        print(subtract(a, b))
    elif op == "*":
        print(multiply(a, b))
    elif op == "/":
        print(divide(a, b))
    else:
        print("Wrong operation!")

except ValueError:
    print("Please enter numbers only!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
finally:
    print("Done!")