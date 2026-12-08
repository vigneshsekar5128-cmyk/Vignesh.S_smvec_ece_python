a = input("Enter a number sequence:  ")
e = len(a)
b = []
for i in range (0,e):
    c = a[i]
    b.append(c)
max_digit = max(b)
min_digit = min(b)
print("Maximum Digit:",max_digit)
print("Minimum Digit:",min_digit)

\\
number = abs(int(input("Enter a number:  ")))
largest = 0
smallest = 9
if number == 0:
    largest = 0
    smallest = 0
while number > 0:
    digit = number % 10
    if digit > largest:
        largest = digit
    if digit < smallest:
        smallest = digit
    number //= 10
print("Largest digit =", largest)
print("Smallest value =",smallest)
    
