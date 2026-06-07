# A list can contain many data types
# A list is mutable

# A list of different datatypes
friend = ["Apple", 4, "Name", 50.5, False]
print(friend)
print(friend[2])
print(friend[1:3])
friend.append("Mobashshir")
print(friend)

# List of numbers
numbers = [4,2,6,1,6,54,23]
print(numbers)
numbers.insert(3,23)    # (index_number,value)
print(numbers)
numbers.sort()
print(numbers)
numbers.reverse()
print(numbers)
numbers.pop(2)
print(numbers)