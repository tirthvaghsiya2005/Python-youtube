# 1. Write a Python program to accept marks of four subjects and display them in ascending order.
mark = []

f1 = int(input("Enter the of the first mark: "))
mark.append(f1)
f2 = int(input("Enter the of the second mark: "))
mark.append(f2)
f3 = int(input("Enter the of the third mark: "))
mark.append(f3)
f4 = int(input("Enter the of the fourth mark: "))
mark.append(f4)
mark.sort()

print("The marks are: ", mark)


# 2. Write a Python program to find the sum of all items in a list.
l = [1,2,3,4,5,6,7,8,9]
print(sum(l)) # 45
 

# 3. count the number of occurrences of a specific item in a list.
a = [1, 2,3,45,11,2,1,12,11,11,21,2,1,2,3,4,5,6,7,8,9]
n = a.count(11) # count of 11 in list a
print(n) # 3
