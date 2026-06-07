# Dictionary is mutablep

marks = {
    "Apple":75,
    "Mango":97,
    "Banana":62,
    54:"Grapes"
}

print(marks)
print(marks["Banana"])
print(marks.keys())
print(marks.values())
marks.update({"Apple":0})
print(marks)
print(marks.get("Pineapple"))
marks.pop("Mango")
print(marks)

print(len(marks))