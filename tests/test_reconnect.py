
import socket
import ssl
import json

HOST = '127.0.0.1'
PORT = 5000

def connect_and_test():

    context = ssl.create_default_context(cafile='server.crt')

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        with context.wrap_socket(
            client,
            server_hostname='localhost'
        ) as tls_socket:

            tls_socket.connect((HOST, PORT))

            message = {
                'action': 'login',
                'username': 'concurrency_test',
                'password': 'WrongPassword123'
            }

            tls_socket.sendall(
                (json.dumps(message) + '\n').encode('utf-8')
            )

            response = tls_socket.recv(4096)

            print(response.decode('utf-8'))

    finally:
        client.close()


print('Client 1:')
connect_and_test()

print('\nClient 2:')
connect_and_test()
