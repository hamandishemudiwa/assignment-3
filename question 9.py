import re

# I. Extract emails
text = "Contact us at test@example.com or support@domain.org"
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}", text)
print("Emails:", emails)

# II. Validate date (YYYY-MM-DD)
date_pattern = r"^\d{4}-\d{2}-\d{2}$"
date = "2025-09-09"
print("Valid date:", bool(re.match(date_pattern, date)))

# III. Replace word
sentence = "Python is great. Python is fun."
replaced = re.sub(r"Python", "Java", sentence)
print("Replaced:", replaced)

# IV. Split by non-alphanumeric
string = "Hello, world! Python3_is#cool"
parts = re.split(r"\W+", string)
print("Split:", parts)