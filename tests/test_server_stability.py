
import socket
import ssl
import json

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

context = ssl.create_default_context(cafile='server.crt')

tls_socket = context.wrap_socket(
    client,
    server_hostname='localhost'
)

try:
    tls_socket.connect(('127.0.0.1', 5000))

    test_messages = [
        b'{"action": "login", "username": }\n',
        b'\xff\n',
        b'["not", "a", "dictionary"]\n',
        b'{"action": "unknown"}\n',
        b'{"action": "login", "username": "test", "password": "Test12345"}\n'
    ]

    for message in test_messages:

        tls_socket.sendall(message)

        response = tls_socket.recv(4096)

        print('Response:', response.decode('utf-8', errors='replace'))

finally:
    tls_socket.close()
