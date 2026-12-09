
# Simple Calculator using Python Functions

# Define calculator function
def calculator(num1, num2, operation):

    if operation == "+":
        return num1 + num2

    elif operation == "-":
        return num1 - num2

    elif operation == "*":
        return num1 * num2

    elif operation == "/":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return num1 / num2

    else:
        raise ValueError("Invalid mathematical operation")


# Define main function
def main():

    print("Welcome to Python Calculator")

    while True:

        try:
            # Get user input
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            operation = input("Enter operation (+, -, *, /): ")

            # Call calculator function
            result = calculator(num1, num2, operation)

            # Display result
            print("Result:", result)

        except ValueError as e:
            print("Invalid input:", e)

        except ZeroDivisionError as e:
            print("Error:", e)

        # Ask user to continue
        choice = input("Continue calculation? (yes/no): ")

        if choice.lower() != "yes":
            print("Thank you for using the calculator!")
            break


# Execute the main function
if __name__ == "__main__":
    main()
