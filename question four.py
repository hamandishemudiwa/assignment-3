names = ["Alice", "Bob", "Charlie", "Diana"]

# Write names to file
with open("names.txt", "w") as file:
   for name in names:
       file.write(name + "\n")

# Read and print names
with open("names.txt", "r") as file:
   for line in file:
       print(line.strip())
