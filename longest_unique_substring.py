
text = input("Enter a string: ")

seen = {}
left = 0
maximum_length = 0

for right in range(len(text)):

    char = text[right]

    if char in seen and seen[char] >= left:
        left = seen[char] + 1

    seen[char] = right

    current_length = right - left + 1

    maximum_length = max(maximum_length, current_length)

print("Longest substring length:", maximum_length)
