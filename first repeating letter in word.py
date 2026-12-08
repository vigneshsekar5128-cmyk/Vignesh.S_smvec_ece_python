word = input()
found = False
for ch in word:
    if word.count(ch) != 1:
        print(ch)
        found = True
        break
if not found:
    print("No repeating Character.")
