n = int(input())
is_prime = True
if n < 2:
    is_prime = False
else:
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
if is_prime:
    print("Print")
else:
    print("Not Prime")
    
