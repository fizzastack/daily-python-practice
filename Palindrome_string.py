def is_palindrome(text):
    text = text.lower()

    if text == text[::-1]:
        return True
    else:
        return False


word = "Madam"

if is_palindrome(word):
    print("Palindrome")
else:
    print("Not a palindrome")
