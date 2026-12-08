a = int(input("Enter the even number :"))
mid = a//2 
for i in range(a):
    for j in range(a):
        if ( i == 0) or (j == 0) or (i == mid):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
