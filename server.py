import socket

server = socket.socket()
server.bind(("127.0.0.3", 5000))
server.listen(1)

print("Server waiting for connection...")

conn, addr = server.accept()
print("Connected to:", addr)

while True:
    # receive message from client
    client_msg = conn.recv(1024).decode()
    print("Client:", client_msg)

    if client_msg.lower() == "exit":
        break

    # send reply to client
    msg = input("Server: ")
    conn.send(msg.encode())

    if msg.lower() == "exit":
        break

conn.close()

