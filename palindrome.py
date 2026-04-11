# Write a function that checks if a string is a palindrome.

                                             # Brute Force/ Simple Method


def is_palindrome(s):
    s = s.lower()        # Convert to lowercase for case-insensitive comparison
    result = ""          # Initialize empty string to store reversed string
    for char in s:
        result = char + result      # Prepend each character to build reversed string (Prepend = Prepend means adding something to the front/beginning instead of the end.)
    return s == result     # Return True if original string equals reversed string

print(is_palindrome("madam"))



                                          # (Optimized/Pythonic Approach(any short, smart nd efficient method))


def check_palindrome(s):
    s = s.lower()       # Convert to lowercase for case-insensitive comparison
    return s == s[::-1]     # s[::-1] reverses the string using slicing, compare with original

print(check_palindrome("mom"))