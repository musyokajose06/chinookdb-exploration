import sqlite3

conn = sqlite3.connect("chinook.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM Artist LIMIT 5")
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()
