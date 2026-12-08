a = input("Enter the name: ")
words = a.split()
result = ""
for word in words:
    result += word[0].upper() + "."
print(result[:-1])
    
