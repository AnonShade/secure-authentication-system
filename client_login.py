import socket
import json
import ssl
from network_receive import receive_message,IncompleteMessageError,MessageToolLargeError

client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
ssl_context = ssl.create_default_context(cafile='server.crt')
response = None
try :

    client.connect(('127.0.0.1',5000))
    print('connected to server!!!')

except ConnectionRefusedError :
    print('the server is not available!!!')
    client.close()
    exit()

try :

    tls_sockets = ssl_context.wrap_socket(
        client,
        server_hostname='localhost'
    )

except ssl.SSLError as error :
    print(f'TLS connection failed : {error}')
    client.close()
    exit()

except OSError as error :
    print(f'Connection error : {error}')
    client.close()
    exit()
    
print('1 => login')
print('2 => register')
print()

choice = input('choose an option : ')

if choice == '1' :
    action = 'login'

elif choice == '2' :
    action = 'register'

else :
    print('invalid choice!!!')
    tls_sockets.close()
    exit()

username = input('Enter ur name : ')
password = input('Enter ur password : ')

request = {

    'action' : action,
    'username' : username,
    'password' : password

}



try :

    try :

        request_encoded = json.dumps(request).encode('utf-8') + b'\n'
        tls_sockets.sendall(request_encoded)

        for message in receive_message(tls_sockets) :
            message_decoded = message.decode('utf-8')
            response = json.loads(message_decoded)

            break
    except json.JSONDecodeError as error :
        print(f'Invalid Json received : {error}')
    except UnicodeDecodeError as error :
        print(f'Invalid UTF-8 received : {error}')

except ssl.SSLError as error :
    print(f'TLS error : {error}')

except ConnectionResetError as error :
    print(f'ConnectionResetError : {error}')

except OSError as error :
    print(f'Socket error : {error}')

except MessageToolLargeError as error :
    print(f'The message too large : {error}')

except IncompleteMessageError as error :
        print(f'Incompleted message : {error}')

finally:
    tls_sockets.close()




if response is not None :

    if isinstance(response,dict) :
        server_message = response.get('message')
        print(server_message)

    else :
        print('Invalid response structure received!!!')

else :
    print('No response received from server!!!')