import sqlite3
import time
import logging
from password_manager import verify_password,hash_password,dummy_hash,dummy_salt


def init_db() :

    connection = sqlite3.connect('users.db')
    try :

        cursor_interface = connection.cursor()

        cursor_interface.execute(
                                    '''CREATE TABLE IF NOT EXISTS users (
                                                        id INTEGER PRIMARY KEY,
                                                        username TEXT UNIQUE NOT NULL,
                                                        pass_hash BLOB NOT NULL,
                                                        salt BLOB NOT NULL,
                                                        failed_attempts INTEGER NOT NULL DEFAULT 0,
                                                        locked_until REAL DEFAULT NULL
                                                        )
                                ''')

        cursor_interface.execute('PRAGMA table_info(users)')
        columns = [column[1] for column in cursor_interface.fetchall()]

        if 'failed_attempts' not in columns:
            cursor_interface.execute(
                                        'ALTER TABLE users ADD COLUMN failed_attempts INTEGER NOT NULL DEFAULT 0'
                                        )

        if 'locked_until' not in columns:
            cursor_interface.execute(
                                        'ALTER TABLE users ADD COLUMN locked_until REAL DEFAULT NULL'
                                        )
        
        connection.commit()

    finally :

        connection.close()



def create_user(username,password) :
    connection = sqlite3.connect('users.db')

    try :
        cursor_interface = connection.cursor()
        pass_hash , salt = hash_password(password)
    
        cursor_interface.execute(
            'INSERT INTO users (username,pass_hash,salt) VALUES (?,?,?)',
            (username,pass_hash,salt)
        )

        connection.commit()
        return True
    except sqlite3.IntegrityError :
        connection.rollback()
        return False

    finally :
        connection.close()





def login(username, password):

    connection = sqlite3.connect('users.db')

    try:
        cursor_interface = connection.cursor()

        cursor_interface.execute(
            '''
            SELECT pass_hash, salt, locked_until
            FROM users
            WHERE username = ?
            ''',
            (username,)
        )

        user = cursor_interface.fetchone()

        user_exist = user is not None

        if user_exist :
            pass_hash, salt, locked_until = user

        else :
            pass_hash = dummy_hash
            salt = dummy_salt
            locked_until = None

        password_valid = verify_password(password,salt,pass_hash)
        if not user_exist :
            return {'status' : 'failed'}
        
        current_time = time.time()

        if locked_until is not None and current_time < locked_until:

            return {
                'status': 'failed'
            }

        cursor_interface.execute('BEGIN IMMEDIATE')

        cursor_interface.execute(
            '''
            SELECT failed_attempts, locked_until
            FROM users
            WHERE username = ?
            ''',
            (username,)
        )

        account_state = cursor_interface.fetchone()

        if account_state is None:
            connection.rollback()
            return {'status': 'failed'}

        failed_attempts, locked_until = account_state

        current_time = time.time()

        if locked_until is not None and current_time < locked_until:

            connection.rollback()

            return {
                'status': 'failed'
            }

        if locked_until is not None and current_time >= locked_until:
            failed_attempts = 0
            locked_until = None

        if password_valid:

            cursor_interface.execute(
                '''
                UPDATE users
                SET failed_attempts = 0,
                locked_until = NULL
                WHERE username = ?
                ''',
                (username,)
            )

            connection.commit()

            logging.info(f'Successful login for username: {username}')

            return {'status': 'success'}

        failed_attempts += 1

        if failed_attempts >= 3:

            locked_until = time.time() + 60

            cursor_interface.execute(
                '''
                UPDATE users
                SET failed_attempts = ?,
                locked_until = ?
                WHERE username = ?
                ''',
                (failed_attempts, locked_until, username)
            )

            logging.warning(
                f'Account locked for username: {username}'
            )

        else:

            cursor_interface.execute(
                '''
                UPDATE users
                SET failed_attempts = ?,
                locked_until = NULL
                WHERE username = ?
                ''',
                (failed_attempts, username)
            )

        connection.commit()

        logging.warning(
            f'Failed login attempt for username: {username}'
        )

        return {'status': 'failed'}

    finally:
        connection.close()








