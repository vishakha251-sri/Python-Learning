                                           # Brute Force/Simple Method

def check_even_odd(num):   # num = input/parameter
   if num % 2 == 0:       # % = remainder, if divided by 2 gives remainder 0 = Even
       return "Even"
   else:
       return "Odd"

print(check_even_odd(6))   # calling function with input/argument



                                         # OR #    (Optimized/Pythonic Approach(any short, smart nd efficient method))

def check_number_even_odd(num):
    return "Even" if num % 2 == 0 else "Odd"


print(check_number_even_odd(55))





