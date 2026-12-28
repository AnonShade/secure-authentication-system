import socket
import ssl

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

context = ssl.create_default_context(cafile='server.crt')

client.connect(('127.0.0.1', 5000))

tls_socket = context.wrap_socket(
    client,
    server_hostname='localhost'
)

message = b'A' * 5000 + b'\n'

tls_socket.sendall(message)