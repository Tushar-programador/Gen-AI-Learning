spice_mix = set()

# Adding elements to the set
# Note: Duplicates will be ignored
# i can chage the set but the memory address will remain the same

print(spice_mix)
print(type(spice_mix))
print(id(spice_mix))  # Print the memory address of the set object

spice_mix.add("cinnamon")
print(spice_mix)
print(id(spice_mix))  # Print the memory address of the same set object