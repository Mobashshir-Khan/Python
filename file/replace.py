with open("replace.txt","r") as f:
    content = f.read().lower()
    new = content.replace("donkey","######")
    f.close()

with open("replace.txt","w") as f:
    f.write(new)
    f.close()