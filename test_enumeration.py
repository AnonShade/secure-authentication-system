import time
from database import login

TEST_PASSWORD = 'WrongTestPassword123'
EXISTING_USER = 'mohammad'
NON_EXISTING_USER = 'user_does_not_exist'

def measure_login(username):

    start = time.perf_counter()

    result = login(username, TEST_PASSWORD)

    elapsed = time.perf_counter() - start

    return result, elapsed


for i in range(5):

    existing_result, existing_time = measure_login(EXISTING_USER)

    missing_result, missing_time = measure_login(NON_EXISTING_USER)

    print(f'\nRound {i + 1}')
    print(f'Existing user: {existing_result} | {existing_time:.4f}s')
    print(f'Non-existing user: {missing_result} | {missing_time:.4f}s')





# Another code to test users_enumeration

# import time
# import sqlite3
# from database import login

# EXISTING_USER = 'mmmm'
# NON_EXISTING_USER = 'user_does_not_exist'
# TEST_PASSWORD = 'WrongTestPassword123'


# def reset_account():

#     connection = sqlite3.connect('users.db')

#     try:
#         cursor = connection.cursor()

#         cursor.execute(
#             '''
#             UPDATE users
#             SET failed_attempts = 0,
#                 locked_until = NULL
#             WHERE username = ?
#             ''',
#             (EXISTING_USER,)
#         )

#         connection.commit()

#     finally:
#         connection.close()


# def measure_login(username):

#     start = time.perf_counter()

#     result = login(username, TEST_PASSWORD)

#     elapsed = time.perf_counter() - start

#     return result, elapsed


# reset_account()

# existing_times = []
# missing_times = []


# for i in range(5):

#     if i % 2 == 0:

#         reset_account()
#         existing_result, existing_time = measure_login(EXISTING_USER)

#         missing_result, missing_time = measure_login(NON_EXISTING_USER)

#     else:

#         missing_result, missing_time = measure_login(NON_EXISTING_USER)

#         reset_account()
#         existing_result, existing_time = measure_login(EXISTING_USER)

#     existing_times.append(existing_time)
#     missing_times.append(missing_time)

#     print(f'\nRound {i + 1}')
#     print(f'Existing: {existing_result} | {existing_time:.4f}s')
#     print(f'Missing: {missing_result} | {missing_time:.4f}s')

# print('\nAverage existing:', sum(existing_times) / len(existing_times))
# print('Average missing:', sum(missing_times) / len(missing_times))

# reset_account()