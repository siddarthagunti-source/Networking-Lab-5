
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('localhost', 12345))

server.listen(1)

print("Echo Server is waiting for connection...")

conn, addr = server.accept()

print("Connected to:", addr)

while True:
    data = conn.recv(1024).decode()

    if not data or data.lower() == "exit":
        break

    print("Client:", data)

    conn.send(data.encode())

conn.close()
server.close()

print("Server closed")
