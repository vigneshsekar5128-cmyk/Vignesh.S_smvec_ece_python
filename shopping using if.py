a = int(input("Enter the amount:  "))
b = a - (a*(20/100)) 
c = a - (a*(10/100))
d = a - (a*(5/100))
if (a >= 10000):
    print("discounted amount:  ",b)
elif(a >=5000):
    print("discounted amount:  ",c)
elif(a >= 2000):
    print("discounted amount:  ",d)
else:
    print("invalid")
