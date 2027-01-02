def are_anagrams(str1, str2):
    str1 = str1.lower()
    str2 = str2.lower()

    if sorted(str1) == sorted(str2):
        return True
    else:
        return False


str1 = "listen"
str2 = "silent"

print("Are anagrams?", are_anagrams(str1, str2))
