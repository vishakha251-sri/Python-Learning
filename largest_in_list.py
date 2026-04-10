                                            # Brute Force/ Simple Method

list = [0,2,3,6,8,9]   # created a list of numbers

def find_largest(lst):
    largest = lst[0]   # Assuming first element is largest at the start
    for num in lst:    # Loop through each number in the list
        if num > largest:   # If current number is greater than largest
            largest = num   # Update largest with the new bigger number
    return largest          #Return the final largest number

print(find_largest(list))   # Calling function with list as argument




                                            # (Optimized/Pythonic Approach(any short, smart nd efficient method))

def find_the_largest(lst):
    return max(lst)        # Using built-in max() to directly find largest

print(find_the_largest(list))  # Calling optimized function with list as argument