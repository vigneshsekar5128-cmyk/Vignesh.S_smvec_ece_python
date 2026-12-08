a = 7
for i in range(a):
    for j in range(a):
        if((j == 0) or (i + j == 6 and i <= 3)or(i == j and i >= 3)):
            print("*", end=" ")
        else:
            print(" ",end=" ")
    print()
