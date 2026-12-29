math = 50
chem = 50
phy = 50
print(id(math))
print(id(chem))
print(id(phy))

# it creates same memory and uses same address if all the data is same if value same memor same
math = 50
chem = 50
phy = 51
print(id(math))
print(id(chem))
print(id(phy))