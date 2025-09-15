import urllib.request
import json
import sqlite3

# API GET request example using urllib
with urllib.request.urlopen("https://api.github.com") as response:
    data = response.read().decode()
    json_data = json.loads(data)
    print(json_data)

# SQLite database example
conn = sqlite3.connect("example.db")
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")
cursor.execute("INSERT INTO users (name) VALUES (?)", ("Alice",))
conn.commit()

cursor.execute("SELECT * FROM users")
print(cursor.fetchall())

conn.close()