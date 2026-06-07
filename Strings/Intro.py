# Strings are immutable
# String is a squence of character enclosed in a quotes

# Ways to write String
# 1. 'mobashshir'
# 2. "mobashshir"
# 3. '''mobashshir'''

# Indexing in strings

name = "Mobashshir"
nameshort1 = name[0:5]   # from index 0 to index 4 excluding 5
nameshort2 = name[-4:-1]
nameshort3 = name[:5]
nameshort4 = name[0:]
character1 = name[5]     # index 5
character2 = name[-2]

print(name)
print(nameshort1)
print(nameshort2)
print(nameshort3)
print(nameshort4)
print(character1)
print(character2)

# Skipping in string

skip = name[1:8:3]
print(skip)