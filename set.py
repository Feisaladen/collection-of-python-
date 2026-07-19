colors = { "red", "green", "blue"}
colors.add("yellow")
colors.remove("red")
print(colors)

print(colors)

#set operation
a = { 1, 2, 3, 4,}
b = { 3, 4, 5, 6}

print(a|b) #union  is combine both sets to print out one 
print(a&b) #intersection = what is in both
print(a-b) #diffrence 
print(a^b) #symetric diffrence