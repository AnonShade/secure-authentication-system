import sqlite3
from database import login

TEST_USER = 'lock'


def reset_account():

    connection = sqlite3.connect('users.db')

    try:
        cursor = connection.cursor()

        cursor.execute(
            '''
            UPDATE users
            SET failed_attempts = 0,
                locked_until = NULL
            WHERE username = ?
            ''',
            (TEST_USER,)
        )

        connection.commit()

    finally:
        connection.close()


reset_account()

for attempt in range(1, 5):

    result = login(TEST_USER, 'WrongTestPassword123')

    print(f'Attempt {attempt}: {result}')