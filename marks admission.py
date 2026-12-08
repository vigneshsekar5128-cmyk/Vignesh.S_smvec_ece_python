a = int(input("Enter the mathematics marks:  "))
b = int(input("Enter your physics marks:  "))
c = int(input("Enter your chemistry marks:  "))
d = a+b+c
if(a >= 60):
    if(b >= 50):
        if(c >= 50):
            if(d >= 180):
                print("Eligible for admission")
            else:
                print("Not eligible for exam")
        else:
            print("Sorry low chemistry marks.Not eligible for exam")
    else:
        print("Sorry low physics marks.Sorry low chemistry marks.Not eligible for exam")
else:
    print("Sorry low mathematics marks.Sorry low physics marks.Sorry low chemistry marks.Not eligible for exam")
        
