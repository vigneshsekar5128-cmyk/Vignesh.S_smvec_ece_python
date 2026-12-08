n = input("Enter words:  ")
a = n.upper()
count = 0
for i in a:
    if(i == "A"or i =="E"or i == "I"or i == "O"or i =="U"):
        count += 1
print(count)
