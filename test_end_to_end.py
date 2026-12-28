import sqlite3

connection = sqlite3.connect('users.db')

cursor = connection.cursor()

cursor.execute(
    '''
    SELECT username, pass_hash, salt, failed_attempts
    FROM users
    WHERE username = ?
    ''',
    ('e2e_test_user',)
)

account = cursor.fetchone()

print(account)

connection.close()