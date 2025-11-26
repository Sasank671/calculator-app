import sys

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero")
    return x / y

def main():
    print("--- Simple Calculator CLI ---")
    # For CI/CD demonstration, we will just print a success message
    # In a real run, you would use input() here.
    print("Calculator module loaded successfully.")
    
    # Example usage for log output
    print(f"Test Run: 10 + 5 = {add(10, 5)}")

if __name__ == "__main__":
    main()