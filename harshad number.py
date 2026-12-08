a = input("Enter a number to find a harshad number:  ")
summ = 0
length = len(a)
b = int(length)
for i in range(0,b):
    summ += (a[i])
if int(a)%summ == 0:
    print("it is a harshad number")
else:
    print("it is not a harshad number.")

    

