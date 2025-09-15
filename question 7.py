class NegativeNumberError(Exception):
   """Exception raised when a number is negative."""
   pass


def check_positive(num):
   if num < 0:
       raise NegativeNumberError("Negative numbers are not allowed.")
   return True


try:
   check_positive(-5)
except NegativeNumberError as e:
   print("Caught exception:", e)
