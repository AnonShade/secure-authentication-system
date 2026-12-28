import socket
import ssl
import struct

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

context = ssl.create_default_context(cafile='server.crt')

client.connect(('127.0.0.1', 5000))

tls_socket = context.wrap_socket(
    client,
    server_hostname='localhost'
)

tls_socket.sendall(b'{"action": "login"}\n')
response = tls_socket.recv(2048)
print(response.decode('utf-8'))

tls_socket.close()