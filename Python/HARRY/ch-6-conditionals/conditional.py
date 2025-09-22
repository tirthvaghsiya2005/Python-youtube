# if elif else ladder
# This program checks if a person is an adult or a minor based on their age.

age = int(input("Enter your age: "))

if (age % 2 == 0):
    print("Your age is an even number.")
# else:
#     print("Your age is an odd number.")

if (age >= 18 and age < 100):
    print("You are an adult.")
    print("You can vote.")

elif (age < 0):
    print("Invalid age entered.")
    print("Age cannot be negative.")  

elif (age == 0):
    print("You are a newborn.")
    print("You cannot vote.")

elif (age > 100):
    print("You are a centenarian.")
    print("You can vote, but please take care of your health.")        

else:
    print("You are a minor.")
    print("You cannot vote.")

print("Thank you for using the age checker program.")

# This program checks if a person is an adult or a minor based on their age.
# It uses an if-elif-else ladder to determine the appropriate message to display.

# age = int(input("Enter your age: "))
# if age >= 18:
#     print("yes, you can vote")
# elif age < 0:
#     print("Invalid age entered.")
# elif age == 0:
#     print("You are a newborn.")
# else:
#     print("You are a minor.")
#     print("You cannot vote.")
# The program checks if the age is valid and prints the appropriate message.            

