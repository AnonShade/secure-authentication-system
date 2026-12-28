
import threading
import ssl
import socket
from concurrent.futures import ThreadPoolExecutor

HOST = '127.0.0.1'
PORT = 5000

USERNAME = 'concurrency_test'
PASSWORD = 'WrongPassword123'

def test_client():

    context = ssl.create_default_context(cafile='server.crt')

    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        with context.wrap_socket(
            client,
            server_hostname='localhost'
        ) as tls_socket:

            tls_socket.connect((HOST, PORT))

            message = {
                'action': 'login',
                'username': USERNAME,
                'password': PASSWORD
            }

            import json

            tls_socket.sendall(
                (json.dumps(message) + '\n').encode('utf-8')
            )

            response = tls_socket.recv(4096)

            print(
                f'{threading.current_thread().name} | '
                f'Response: {response.decode("utf-8")}'
            )

    except Exception as error:
        print(f'Client Error: {error}')


with ThreadPoolExecutor(max_workers=5) as executor:

    futures = [
        executor.submit(test_client)
        for _ in range(5)
    ]

    for future in futures:
        future.result()
