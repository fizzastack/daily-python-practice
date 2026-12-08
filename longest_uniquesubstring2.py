def longest_unique_substring(s):
    char_index = {}
    left = 0
    max_length = 0

    for right in range(len(s)):
        char = s[right]

        if char in char_index and char_index[char] >= left:
            left = char_index[char] + 1

        char_index[char] = right

        current_length = right - left + 1
        max_length = max(max_length, current_length)

    return max_length


# Test cases
print(longest_unique_substring("abcabcbb"))
print(longest_unique_substring("bbbbb"))
print(longest_unique_substring("pwwkew"))
print(longest_unique_substring(""))
print(longest_unique_substring("abcdef"))
