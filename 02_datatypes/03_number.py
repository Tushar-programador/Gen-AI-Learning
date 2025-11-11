a = 4
b = 5
c = a + b
print(c)  # Output: 9
print(type(c))  # Output: <class 'int'>

print(id(c))  # Print the memory address of the integer object
c = c * 2
print(c)  # Output: 18
print(id(c))  # Print the memory address of the new integer object
# Demonstrating integer operations and immutability in Python
print("Initial value of c:", c)
c += 3
print("Value of c after addition:", c)
print("Memory address of c after addition:", id(c))

c  *= 2
print("Value of c after multiplication:", c)