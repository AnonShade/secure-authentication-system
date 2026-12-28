import socket
import threading
import time
import json
import re
import logging
import ssl
from database import init_db,create_user,login
from logging.handlers import RotatingFileHandler
from network_receive import receive_message,MessageToolLargeError,IncompleteMessageError


log_handler = RotatingFileHandler(
    'server.log',
    maxBytes=1024 * 1024,
    backupCount=3,
    encoding='utf-8'
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[log_handler]
)


rate_limit_data = {}
rate_limit_lock = threading.Lock()


server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ssl_context.load_cert_chain(
     certfile='server.crt',
     keyfile='server.key'
)
server.bind(('127.0.0.1',5000))
server.listen(3)

print('waiting for connection...')




def check_rate_limit(client_ip):

    current_time = time.time()

    with rate_limit_lock:

        if client_ip not in rate_limit_data:
            rate_limit_data[client_ip] = []

        rate_limit_data[client_ip] = [
            timestamp
            for timestamp in rate_limit_data[client_ip]
            if current_time - timestamp < 60
        ]

        if len(rate_limit_data[client_ip]) >= 3:
            return False

        rate_limit_data[client_ip].append(current_time)

        return True



                    
def client_handle(tls_sockets,addr_client) :
   
   print(f"Handling client: {addr_client}")
   try :

        for message in receive_message(tls_sockets) :
                
                try :

                    if not message :

                        response = {
                                                 'success' : False,
                                                 'message' : 'Empty message received'
                                    } 
                             
                        response_encoded = json.dumps(response).encode('utf-8') + b'\n'
                        tls_sockets.sendall(response_encoded)

                        continue

                    message_decoded = message.decode('utf-8')
                    message_as_dict = json.loads(message_decoded)

                    if not isinstance(message_as_dict,dict) :
                        response = {
                        'success' : False,
                        'message' : 'invalid json structure expected an oblect (dict) !!!!!!'
                    }
                        response_encoded = json.dumps(response).encode('utf-8') + b'\n'
                        tls_sockets.sendall(response_encoded)

                        # tls_sockets.sendall(b'A' * 5000 + b'\n')
                        # tls_sockets.sendall(b'Hello World\n')
                        # tls_sockets.sendall(b'\xff\n')
                        # tls_sockets.sendall(b'["hello"]\n')
                        continue

                    action = message_as_dict.get('action')

                    if action not in ('login', 'register'):

                        response = {
                            'success': False,
                            'message': 'invalid action!!!'
                        }

                        response_encoded = json.dumps(response).encode('utf-8') + b'\n'
                        tls_sockets.sendall(response_encoded)
                        continue

                    username = message_as_dict.get('username')
                    password = message_as_dict.get('password')
                    username_pattern = r'^[a-zA-Z0-9_-]+$'
                    
                    if isinstance(username,str) :
                         username = username.strip()


                    if (
                    
                        isinstance(username, str)
                        and 3 <= len(username) <= 30
                        and re.fullmatch(username_pattern, username)
                        and isinstance(password, str)
                        and password.strip()
                        and 8 <= len(password) <= 128
                        
                        ) :

                            if action == 'login':

                                client_ip = addr_client[0]

                                if not check_rate_limit(client_ip):

                                    response = {
                                        'success': False,
                                        'message': 'Too many login attempts. Try again later.'
                                    }
                                    logging.warning(
                                        f'Rate limit exceeded from IP: {client_ip}'
                                    )

                                else:
                                    result = login(username, password)

                                    if result['status'] == 'success':

                                        response = {
                                            'success': True,
                                            'message': 'login successfully!!!'
                                        }
                                        logging.info(
                                            f'Successful login for username: {username} from IP: {client_ip}'
                                        )


                                    else:

                                        response = {
                                            'success': False,
                                            'message': 'invalid username or password!!!'
                                        }
                                        logging.warning(
                                            f'Failed login attempt for username: {username} from IP: {client_ip}'
                                        )

                            elif action == 'register' :
                                result = create_user(username,password)

                                if result :

                                    response = {
                                         'success' : True,
                                         'message' : 'register successfully!!!'
                                    }
                                    
                                else :
                                    
                                    response = {
                                         'success' : False,
                                         'message' : 'username already exist!!!'
                                    }


                    else: 
                            response = {
                                    'success' : False,
                                    'message' : 'invalid username or password!!!'
                            }

                    response_encoded = json.dumps(response).encode('utf-8') + b'\n'
                    tls_sockets.sendall(response_encoded)                
                        
                    
                except UnicodeDecodeError :
                    response = {
                        'success' : False,
                        'message' : 'invalid UTF-8 received!!!'
                    }
                    response_encoded = json.dumps(response).encode('utf-8') + b'\n'
                    tls_sockets.sendall(response_encoded)


                except json.JSONDecodeError :
                    response = {
                        'success' : False,
                        'message' : 'invalid Json received!!!'
                    }
                    response_encoded = json.dumps(response).encode('utf-8') + b'\n'
                    tls_sockets.sendall(response_encoded)


   except ConnectionResetError as error :
        print(f'ConnectionResetError : {error}')

   except MessageToolLargeError as error :
        print(f'Message too large : {error}')
   
   except IncompleteMessageError as error :
        print(f'Incompleted message : {error}')

   except ssl.SSLError as error :
    print(f'TLS error : {error}')

   except OSError as error :
        print(f'Socket error : {error}')

   finally :
        logging.info(
            f'Connection closed for IP: {addr_client[0]}'
        )
        tls_sockets.close()




init_db()


while True :

    client_socket,addr_client = server.accept()
    logging.info(f'New connection from {addr_client[0]}')
    print(f'connected with {addr_client}!!!')


    try :
        tls_sockets = ssl_context.wrap_socket(
            client_socket,
            server_side=True
        )


    except (ssl.SSLError, ConnectionAbortedError) as error:
        logging.error(
            f'TLS handshake failed: {type(error).__name__}: {error}'
        )
        print(f'TLS handshake failed: {type(error).__name__}: {error}')

        client_socket.close()
        continue

    client_thread = threading.Thread(

        target=client_handle,
        args=(tls_sockets,addr_client)

                                )
    
    client_thread.start()