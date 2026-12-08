n = int(input())
i = 2
while n > 1:
    if n % i == 0:
        print(i,end = "")
        n //= 1
    else:
        i += 1

