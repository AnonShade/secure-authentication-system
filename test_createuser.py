import threading
import uuid
from concurrent.futures import ThreadPoolExecutor
from database import create_user

USERNAME = f'concurrency_{uuid.uuid4().hex[:8]}'
PASSWORD = 'TestPassword123'


def attempt_register():

    result = create_user(USERNAME, PASSWORD)

    print(
        f'Thread: {threading.current_thread().name} | '
        f'Result: {result}'
    )

    return result


with ThreadPoolExecutor(max_workers=5) as executor:

    futures = [
        executor.submit(attempt_register)
        for _ in range(5)
    ]

    results = [future.result() for future in futures]


print('\nSuccessful registrations:', results.count(True))
print('Failed registrations:', results.count(False))