# Function to calculate the average of three numbers
def avg():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))
    avg = (a + b + c) / 3
    print(f"The average of {a}, {b} and {c} is {avg}")
    return avg  

avg()  # Function call to execute the avg function