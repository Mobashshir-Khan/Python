def table(n):
    tables = ""
    
    for i in range(1,11):
        tables += f"{n} x {i} = {n*i} \n"
   
    with open(f"Table/table_{n}.txt","w") as f:
        f.write(tables)
        f.close()
       
for i in range(2,21):
    table(i)