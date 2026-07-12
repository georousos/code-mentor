# Παράδειγμα εισόδου: κώδικας με σκόπιμα προβλήματα για δοκιμή του Code Review
import sqlite3

def get_user(db_path, username):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchall()

def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)
