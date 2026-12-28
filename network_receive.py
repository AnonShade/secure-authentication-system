
class MessageToolLargeError(Exception) :
    pass

class IncompleteMessageError(Exception) :
    pass

def receive_message(client_socket) :

    buffer = b''

    while True :

        data = client_socket.recv(2048)

        if data == b'' :
            if buffer :
                raise IncompleteMessageError('Incompleted message!!!')
            return

        buffer += data
        frag_data = buffer.split(b'\n')

        for message in frag_data[:-1] :
            
            if len(message) > 4096 :
                raise MessageToolLargeError('Message exceeds 4096 bytes!!!')
                  
            yield message
                             
        remaining_buffer = frag_data[-1]
        buffer = remaining_buffer

        if len(buffer) > 4096 :
            raise MessageToolLargeError('Message exceeds 4096 bytes')
