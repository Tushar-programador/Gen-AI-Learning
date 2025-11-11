
#This is an example of an immutable data type in Python: integers.
#! A variable holding an integer value cannot be changed in place.
# Instead, when you "change" the value, a new integer object is created in memory.
# Here, we demonstrate this behavior by assigning a value to a variable,
sugar_amount = 5
print(type(sugar_amount))
print(sugar_amount)
print(id(sugar_amount)) # Print the memory address of the integer object  66600885



sugar_amount = 10
print((sugar_amount))
print(id(sugar_amount)) # Print the memory address of the new integer object  66600921
