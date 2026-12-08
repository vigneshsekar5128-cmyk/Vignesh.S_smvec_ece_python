n = int(input())
org = n
reverse = 0
while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10
print(reverse)
if( org == reverse):
    print("Palindrome")
else:
    print("Not a palindrome.")
    
