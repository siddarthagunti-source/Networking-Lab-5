
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('localhost', 12345))

print("Connected to Echo Server")

while True:
    msg = input("Enter message: ")

    client.send(msg.encode())

    if msg.lower() == "exit":
        break

    data = client.recv(1024).decode()

    print("Server Echo:", data)

client.close()
