import logging

logging.basicConfig(
    filename="error_log.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class NegativeNumberError(Exception):
    """Custom exception for negative numbers"""
    pass

# Main Function 

def divide_numbers():
    try:
        print("=== Division Program with Error Handling & Logging ===")

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        # Custom error check
        if a < 0 or b < 0:
            raise NegativeNumberError("Negative numbers are not allowed!")

        result = a / b

    except ZeroDivisionError as e:
        print("Error: Cannot divide by zero!")
        logging.error("ZeroDivisionError occurred", exc_info=True)

    except ValueError as e:
        print("Error: Please enter valid numeric values!")
        logging.error("ValueError occurred", exc_info=True)

    except NegativeNumberError as e:
        print("Error:", e)
        logging.error("NegativeNumberError occurred: " + str(e), exc_info=True)

    except Exception as e:
        print("Unexpected error occurred!")
        logging.error("Unknown error occurred: " + str(e), exc_info=True)

    else:
        print("Division successful!")
        print("Result =", result)

    finally:
        print("✔ Program execution completed.")
        print("✔ Check 'error_log.txt' for error logs if any.")


# Simulating Runtime Errors

def simulate_errors():
    print("\n=== Simulating Errors for Testing Logs ===")

    test_cases = [
        (10, 0),       
        ("abc", 5),    
        (-10, 2),       
        (10, 2)         
    ]

    for case in test_cases:
        try:
            print("\nTesting case:", case)
            a = float(case[0])
            b = float(case[1])

            if a < 0 or b < 0:
                raise NegativeNumberError("Negative numbers not allowed in test case!")

            print("Result:", a / b)

        except Exception as e:
            print("Error occurred:", e)
            logging.error("Simulation error: " + str(e), exc_info=True)


# ------------------ Main ------------------

if __name__ == "__main__":
    divide_numbers()
    simulate_errors()
