
# To write in a file
f = open("file.txt","w")
f.write("I am doing engineering")
f.close()

f = open("file.txt","a")
f.write("\n" \
"I am in first year")
f.close()

# To read a file 
f = open("file.txt","r")
data = f.read()
print(data)
f.close()


