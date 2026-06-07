f = open("poem.txt","r")
content = f.read()
if "twinkle" in content.lower():
    print("Twinkle is there in file")
else:
    print("Twinkle is not there in file")
f.close()