def first_non_repeating(text):
    frequency = {}

    # Count each character
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    # Find first character appearing once
    for char in text:
        if frequency[char] == 1:
            return char

    return None


text = "swiss"

result = first_non_repeating(text)

print("First non-repeating character:", result)
