from database import init_db, create_user, login


import sqlite3

connection = sqlite3.connect('users.db')
cursor = connection.cursor()

cursor.execute(
    'DELETE FROM users WHERE username = ?',
    ('ahmad',)
)

connection.commit()
connection.close()

init_db()

print("Create user:", create_user("ahmad", "Test123"))
print("Correct password:", login("ahmad", "Test123"))
print("Wrong password:", login("ahmad", "Wrong123"))
print("Duplicate user:", create_user("ahmad", "Another123"))