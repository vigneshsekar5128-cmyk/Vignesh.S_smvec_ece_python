a = input("Enter the word:  ")
a = a.lower()
vowels = 0
consonants = 0
for i in a:
    if i in "aeiou":
        vowels += 1
        print("vowels are: ",vowels)
    else:
        consonants += 1
        print("Consonants are:  ",consonants)
