a = input("Enter a value=  ")
f = int(a)
b = len(a)
c = []
for i in range(0,b):
    d = int(a[i])
    e = d**b
    c.append(e)
add = sum(c)
if (add == f):
    print("the given number is a armstrong number")
else:
    print("not an armstrong number")
    
