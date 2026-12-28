
import threading
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from database import login

USERNAME = 'concurrency_test'
WRONG_PASSWORD = 'WrongPassword123'

def attempt_login():

    result = login(USERNAME, WRONG_PASSWORD)

    print(
        f'Thread: {threading.current_thread().name} | '
        f'Result: {result}'
    )

    return result


with ThreadPoolExecutor(max_workers=5) as executor:

    futures = [
        executor.submit(attempt_login)
        for _ in range(5)
    ]

    results = [future.result() for future in futures]


connection = sqlite3.connect('users.db')

try:
    cursor = connection.cursor()

    cursor.execute(
        '''
        SELECT failed_attempts, locked_until
        FROM users
        WHERE username = ?
        ''',
        (USERNAME,)
    )

    account = cursor.fetchone()

    print('\nFinal database state:', account)

finally:
    connection.close()
