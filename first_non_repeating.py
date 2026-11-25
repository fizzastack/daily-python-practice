
text = input("Enter a string: ").lower()

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

found = False

for char in text:
    if frequency[char] == 1:
        print("First non-repeating character:", char)
        found = True
        break

if not found:
    print("No non-repeating character found")
