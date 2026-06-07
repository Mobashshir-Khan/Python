words = ["scam","subscribe","click","buy"]

with open("replace_list_of_word.txt","r") as f:
    content = f.read().lower()

    for word in words:
        content = content.replace(word,"#"*len(word))

    f.close()

with open("replace_list_of_word.txt","w") as f:
    f.write(content)
    f.close()