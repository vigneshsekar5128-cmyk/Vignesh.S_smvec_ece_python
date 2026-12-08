a = int(input("Enter the balance amount:  "))
b = int(input("Enter the withdrawal amount:  "))
if(b > 0):
    if(b%100 == 0):
        if(a > b):
            if(a - b) >= 1000:
                print("Here is your money")
            else:
                print("can't retrive money")
        else:
            print("High amount")
    else:
        print("put values in the divisible of 100")
else:
    print("It can't be a negative number")
    

              
