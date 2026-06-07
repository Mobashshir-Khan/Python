words = {
    "madad": "help",
    "Dar" : "fear",
    "Gussa" : "Anger"
}

print(words.keys())

word = input("Enter the meaning of word you want: ")

print(words.get(word))