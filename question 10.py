import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("localhost", 12345))
server_socket.listen(1)

print("Server listening on port 12345...")
conn, addr = server_socket.accept()
print("Connection from", addr)

conn.sendall(b"Hello from server!")
conn.close()
server_socket.close()
import socket
try:
    client_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client_socket.connect(("localhost",12345))
    message=client_socket.recv(1024).decode()
    print("received: ",message)
    client_socket.close()
except Exception as e:
    print("error:",e)
