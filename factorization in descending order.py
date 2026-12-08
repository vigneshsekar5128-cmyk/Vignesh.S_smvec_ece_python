a = int(input("Enter the number:  "))
b = []
for i in range(0,a+1):
    if (a%i == 0):
        b.append(i)
c = len(b)
for j in range(c-1,-1,-1):
    print(b[j])

