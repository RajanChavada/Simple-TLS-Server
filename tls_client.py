import socket 
import ssl 

# Make sure tls_server.py is in the same directory as this file, or adjust the import path accordingly.
from tls_server import HOST as SERVER_HOST
from tls_server import PORT as SERVER_PORT

HOST = '127.0.0.1'
PORT = 60002


# AF_INET means IPv4 addresses SOCK_STEAM means using TCP 
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) # Allow address reuse

# SSL is used to secure the connection
client = ssl.wrap_socket(client, keyfile="client.key", certfile="client.crt")


if __name__ == '__main__': 
    # Connect to the server
    client.bind((HOST, PORT))

    # Connect to the server using the specified host and port
    client.connect((SERVER_HOST, SERVER_PORT))

    # Start the communication loop
    while True: 
        from time import sleep 

        client.send('Hello world'.encode("utf-8"))

        sleep(1)

