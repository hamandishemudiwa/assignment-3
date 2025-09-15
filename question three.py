while True:
   try:
       num = float(input("Enter a number: "))
       print(f"You entered: {num}")
       break
   except ValueError:
       print("Error: Invalid number. Please try again.")
