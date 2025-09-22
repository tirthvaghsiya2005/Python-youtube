# #question 1
# # Write a program to print the numbers from 1 to 10 using a for loop.
# # n = int(input("Enter a number: "))

# # for i in range(1, 11):
# #     print(f"{n} x {i} = {n*i}")
# # this will print the multiplication table of the number entered by the user



# #question 2
# # Write a program to check if a string starts with a specific letter using the startswith() method.
# # l = [ "apple", "banana", "orange","watermelon"]
# # for name in l:
# #     if(name.startswith("a")): # this will print True or False depending on the first letter of the string
# #        print(f"my fv fruit is {name}")

# #     else:
# #         print(f"my fv fruit is not {name}")



# #question 3
# # n = int(input("Enter a number: "))
# # i = 1
# # while i < 11:
# #     print(f"{n} x {i} = {n*i}")
# #     i += 1
# # this will print the multiplication table of the number entered by the user



# #question 4

# # n = int(input("Enter a number: "))
# # for i in range(3, n):
# #     if n % i == 0:
# #         print(f"{i} is a factor of {n}")
# #         break
# #     else:
# #         print(f"{i} is not a factor of {n}")
# #         break
# # this will print the factors of the number entered by the user





# #question 5
# # n = int(input("Enter a number: "))
# # i = 1
# # sum = 0
# # while i <= n:
# #     sum += i
# #     i += 1
# # print(f"The sum of the {n} numbers is {sum}")
# # this will print the sum of the n numbers entered by the user



# #question 6
# #factorial of a number
# # n = int(input("Enter a number: "))
# # product = 1
# # for i in range(1, n+1):
# #     product *= i
# # print(f"The factorial of {n} is {product}")
# # this will print the factorial of the number entered by the user



# #question 7
# # n = int(input("Enter a number: "))
# # for i in range(1, n+1):
# #     print(" "* (n-i), end="")
# #     print("*" * (2*i-1), end="")
# #     print(" ")
# # this will print the pyramid of the number entered by the user



# #question 8
# # n = int(input("Enter a number: "))
# # for i in range(1, n+1):
# #     print("*" * i, end="")
# #     print(" ")
# # this will print the pyramid of the number entered by the user


# #question 9
# # n = int(input("Enter a number: "))
# # for i  in range(1, n+1):
# #     if(i == 1 or i == n):
# #         print("*"* n, end="")
# #     else:
# #         print("*" , end="")
# #         print(" "*  (n-2), end="")    
# #         print("*", end="")
# #     print(" ")                   




# #question 10
# n = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(f"{n} x {11-i} = {n*(11-i)}")
# # this will print the reverse multiplication table of the number entered by the user



n = 2
i = 1
while i < 11:       
  print(f"{n} x {i} = {n*i}")
  i += 1
# this will print the multiplication table of 2 from 1 to 90


l = ["apple", "banana", "orange","watermelon","book"]
for name in l:
    if(name.startswith("b")): # this will print True or False depending on the first letter of the string
       print(f"my fv fruit is {name}")


n = 10
for i in range(3, n):
    if n % i == 0:
        print(f"{i} is a factor of {n}")
        break
    else:
        print(f"{i} is not a factor of {n}")
        break



n = 500
i = 1
sum = 0
while i <= n:
    sum += i
    i += 1
print(f"The sum of the {n} numbers is = {sum}")
# this will print the sum of the n numbers entered by the user   



n = 5
product = 1
for i in range(1, n+1):
    product *= i
print(f"The factorial of {n} is {product}")
# this will print the factorial of the number entered by the user



n = 5
for i in range(1, n+1):
    print("*"* i, end="")
   
    print(" ") 
print("end") 



n = 5
for i  in range(1, n+1):
    if(i == 1 or i == n):
        print(" * "* 3, end="")
    else:
        print(" * " , end="")
        print(" "*  (n-2), end="")    
        print(" * ", end="")
    print(" ")  
print("end")