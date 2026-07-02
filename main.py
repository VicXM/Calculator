def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

from art import logo

def calculator():
    print(logo)
    operate = True

    num1 = float(input("What's the first number? "))

    while operate:
        operation_symbol = input("What's the operation? Type '+', '-', '*', or '/' ")
        num2 = float(input("What's the second number? "))

        solution = operations[operation_symbol](num1, num2)
        print(f"The result is {solution}.")

        keep_going = input("Do you want to continue with the previous result? Type 'yes' or 'no'. ").lower()

        if keep_going == "yes":
            num1 = solution
        else:
            print("\n" * 5)
            calculator()

calculator()
