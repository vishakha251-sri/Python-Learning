                                     # Brute Force/ Simple Method

def reverse_string(s):      # (s) input as string(Parameter)
    return s[:: -1]         # for reverse s[:: -1], it's slicing (start : stop : step), (-1 means reversing string)

print(reverse_string("Learning"))
print(reverse_string("Python"))



                                       # OR #     (Optimized/Pythonic Approach(any short, smart nd efficient method))

def reverse_the_string(s):
    result = ""             # Creating an empty string variable reversed_str where we will store our reversed string
    for char in s:          # We are looping through each character of the string one by one from left to right

        result = char + result   #  We are adding each character to the front of result
    return result

print(reverse_the_string("Learning"))    # calling function with two different strings
print(reverse_the_string("Python"))