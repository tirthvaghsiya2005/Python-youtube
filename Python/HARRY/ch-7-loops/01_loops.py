# Example of different types of loops in Python

# For loop example
print("For loop example:")
for i in range(5):
    print(f"Iteration {i}")

# While loop example
print("\nWhile loop example:")
count = 0
while count < 5:
    print(f"Count is {count}")
    count += 1

# Nested loop example
print("\nNested loop example:")
for i in range(3):
    for j in range(2):
        print(f"i = {i}, j = {j}")

# Loop with break and continue
print("\nLoop with break and continue:")
for i in range(10):
    if i == 5:
        print("Breaking the loop at i =", i)
        break
    if i % 2 == 0:
        print(f"Skipping even number {i}")
        continue
    print(f"Processing number {i}")