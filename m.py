a = 7
for i in range(a):
    for j in range(a):
        if((j == 0) or (j == 6)or (i + j == 6  and j >= 3) or (i == j and j <= 3)):
           print("*", end=" ")
        else:
            print(" ",end=" ")
    print()
