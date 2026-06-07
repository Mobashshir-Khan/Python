with open("this.txt","r") as f:
    content1 = f.read()

with open ("that.txt","r") as f:
    content2 = f.read()

if content1 == content2:
    print("The two files are identical")

else:
    print("the two files are not identical")