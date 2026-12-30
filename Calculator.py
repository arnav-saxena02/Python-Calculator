from art import logo

# write out the function for operations
print(logo)

def add(n1, n2):
    return n1 + n2

def subtract (num1, num2):
    return num1 - num2

def multiply (number1, number2):
    return number1 * number2

def divide(number1 , number2):
    return number1 / number2

#TODO 2: Add these 4 functions into a dictionary

Operations= {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide
}

# TODO: Use the dictionary operations to perform the calculations. Multiply 4 * 8 using the dictionary.


Number1 = float(input("Enter your first number: \n"))
operation = input("What you want to do?:(-,+,*,/)\n")
Number2 = float(input("Enter your second number: \n"))


calculation = Operations[operation](Number1, Number2)

print(Number1, operation, Number2, "=", calculation)

repeat = input("do you want to perform more on this Number? yes or no? ")

if repeat.lower() == "yes":

    while repeat.lower() == "yes":
        Number1 = calculation
        operation = input("What you want to do?:(-,+,*,/)\n")
        Number2 = float(input("Enter your second number: \n"))
        calculation2 = Operations[operation](Number1, Number2)
        print(Number1, operation, Number2, "=",calculation2)
        calculation = calculation2
        repeat = input(f"Type 'yes' to continue calculation with {calculation2} and 'no' to start a new calculation.")
        if repeat.lower() == "no":
            break

else:
    Number1 = float(input("Enter your first number: \n"))
    operation = input("What you want to do?:(-,+,*,/)\n")
    Number2 = float(input("Enter your second number: \n"))

    calculation = Operations[operation](Number1, Number2)

    print(Number1, operation, Number2, "=", calculation)
