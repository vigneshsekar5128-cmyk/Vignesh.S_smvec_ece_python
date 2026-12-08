n = int(input("Enter the number:  "))
for i in range(n):
    for j in range(n):
        if (((j == 0 or j == n-1) and i != 0) or  (i == 0 and 0 < j < 6) or (i == 3)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print( )
