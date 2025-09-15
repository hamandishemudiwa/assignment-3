def calculate_average(*args):
   """
   Calculate the average of a variable number of numeric arguments.

   Parameters:
       *args (float or int): Numbers to calculate the average of.

   Returns:
       float: The average of the numbers, or 0 if no numbers are provided.
   """
   if not args:
       return 0
   return sum(args) / len(args)


print(calculate_average(10, 20, 30))  # Example usage
