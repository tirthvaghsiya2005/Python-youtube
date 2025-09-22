# a=1
# b=2
# c=3

# def gretest(a,b,c):
#     if a>b and a>c:
#         return a
#     elif b>a and b>c:
#         return b
#     else:
#         return c
    
# print(f"The gretest number is {gretest(a,b,c)}")
# this is a simple program to find the greatest number among three numbers.


# question = 2
# def f_to_c(f):
#     return (f - 32) * 5 / 9

# f = int(input("Enter temperature in Fahrenheit: "))
# c = f_to_c(f)
# print(f"{f} Fahrenheit is equal to {c:.2f} Celsius")
# this is a simple program to convert Fahrenheit to Celsius.



# question = 3
# def pattern(n):
#     if n == 0:
#         return
#     print("* " * n)
#     pattern(n - 1)
  
# n = int(input("Enter the number of rows: "))
# pattern(n)
# this is a simple program to print a pattern of stars in reverse order.


# question = 4
# def inches_to_cm(inches):
#     return inches * 2.54
# n = int(input("Enter the number of inches: "))
# print(f"{n} inches is equal to {inches_to_cm(n):.2f} cm")
# this is a simple program to convert inches to centimeters.



# question = 5
def multiply(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
n = int(input("Enter a number: "))
multiply(n)
# this is a simple program to print the multiplication table of a number.