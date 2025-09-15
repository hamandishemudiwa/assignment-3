def divide_numbers(numerator, denominator):
   try:
       return numerator / denominator
   except ZeroDivisionError:
       print("Error: Cannot divide by zero.")
   except TypeError:
       print("Error: Both numerator and denominator must be numbers.")


print(divide_numbers(10, 2))
print(divide_numbers(10, 0))
print(divide_numbers(10, "a"))
