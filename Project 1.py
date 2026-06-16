row = int(input("Enter the number of rows = "))
print("Right angled Triangle")
for i in range(1,row+1):
    for j in range(row-1):
        print("",end="")
    for k in range(i):
        print("*",end="")
    print()