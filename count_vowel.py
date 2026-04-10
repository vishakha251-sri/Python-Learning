# Write a function that counts the number of vowels in a string.

                                                # Brute Force/Simple Method

def count_vowel(s):
    vowels = "aeiouAEIOU"   # defining all vowels (upper and lower case)
    count = 0               # initializing counter to 0
    for char in s:          # looping through each character in string
        if char in vowels:  # checking if character is a vowel
            count += 1      # incrementing counter by 1
    return count

print(count_vowel("aeiouAEIOU"))   # calling function with argument


                                               # (Optimized/Pythonic Approach(any short, smart nd efficient method))


def count_every_vowel(s):
    return len([char for char in s if char in "aeiouAEIOU"])   # list comprehension - filter vowels and count

print(count_every_vowel("aeiouAEIOU"))   # calling function with argument